"""ORDER, COMMIT в памяти. B.01 → B.04 без исполнения и публикации."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.application import Draft, confirm
from euforia.g1 import (
    AidConditions,
    AidPlan,
    Decision,
    Finance,
    Government,
    Position,
    SpendingLimit,
    Timekeeping,
)
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.quantities import Coins
from euforia.simulation import State, _prepare, open_g1

START = StartKey(CampaignId(7))


def test_private_decision() -> None:
    state = open_g1(START)
    before = open_g1(START)
    view = state.summary()
    actor = view.crown
    draft = Draft(PlanKey(view.opening), actor, "Бор", 13)
    with pytest.raises(ValueError):
        confirm(state, actor, draft)
    plan = confirm(state, actor, replace(draft, limit=5))
    assert plan is not None
    assert state.time.decisions == ()
    candidate = _prepare(state, actor, plan)
    position = Position(before.time.opening, 1)
    original = AidPlan(PlanKey(before.time.opening), before.government.crown, "Бор", Coins(5))
    assert candidate.time.decisions == (Decision(position, original),)
    assert candidate.time.cursor == 1
    assert candidate.time.year == 1 and candidate.time.closed_years == 0
    assert candidate.conditions == AidConditions(position, "Бор", Coins(5))
    assert candidate.ceiling == SpendingLimit(position, Coins(5))
    assert candidate.base.finance.treasury.balance == Coins(12)
    assert candidate.base == before == state
    with pytest.raises(ValueError, match="уже зарегистрировано"):
        candidate.time.register(replace(plan, limit=Coins(6)))
    assert candidate == _prepare(state, actor, plan)
    object.__setattr__(plan.limit, "value", 6)
    assert candidate.time.decisions[0].request == original
    del candidate
    assert state == before
    assert state.time.cursor == 0


def test_rejected_before_registration(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    other = open_g1(StartKey(CampaignId(8)))
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(5))

    def forbidden(*args: object) -> None:
        pytest.fail("Регистрация до допуска")

    monkeypatch.setattr(Timekeeping, "register", forbidden)
    with pytest.raises(PermissionError):
        _prepare(state, actor, replace(plan, author=other.government.crown))
    for invalid in (
        replace(plan, key=PlanKey(other.time.opening)),
        replace(plan, province="Пойма"),
        replace(plan, limit=Coins(13)),
    ):
        with pytest.raises(ValueError):
            _prepare(state, actor, invalid)
    assert state == open_g1(START)


def test_order_and_reads(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(5))
    calls: list[str] = []
    reads: list[str] = []

    def observe(owner: type, name: str) -> None:
        method = getattr(owner, name)

        def traced(*args: object) -> Any:
            calls.append(name)
            return method(*args)

        monkeypatch.setattr(owner, name, traced)

    def track(section: type, name: str) -> None:
        field = getattr(section, name)

        def read(instance: object) -> Any:
            reads.append(name)
            return field.__get__(instance)

        monkeypatch.setattr(section, name, property(read))

    for owner, name in (
        (Government, "require_right"),
        (Government, "require_plan"),
        (Finance, "check_budget"),
        (Government, "approve"),
        (Timekeeping, "register"),
        (Government, "bind"),
        (Finance, "authorize"),
    ):
        observe(owner, name)
    for section in (State, Finance):
        for name in section.__slots__:
            track(section, name)
    _prepare(state, actor, plan)
    assert calls == [
        "require_right", "require_plan", "check_budget", "approve",
        "register", "bind", "authorize",
    ]
    assert reads == [
        "government", "time", "campaign", "government", "finance",
        "reservation", "payments", "released", "treasury", "treasury",
        "government", "time", "government", "finance",
    ]


@pytest.mark.parametrize("point", ["register", "bind", "authorize"])
def test_discard(monkeypatch: pytest.MonkeyPatch, point: str) -> None:
    state = open_g1(START)
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(5))
    owner = {"register": Timekeeping, "bind": Government, "authorize": Finance}[point]
    method = getattr(owner, point)

    def interrupt(*args: object) -> None:
        method(*args)
        raise RuntimeError("Обрыв после " + point)

    with monkeypatch.context() as fault:
        fault.setattr(owner, point, interrupt)
        with pytest.raises(RuntimeError, match=point):
            _prepare(state, actor, plan)
    before = open_g1(START)
    assert state == before
    assert state.time.cursor == 0
    assert _prepare(state, actor, plan) == _prepare(before, actor, plan)


def test_corrupt_candidate(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(5))
    time = state.time.register(plan)
    entry = time.decisions[0]
    altered = replace(entry, request=replace(plan, limit=Coins(6)))
    for entries in ((), (entry, entry), (altered,)):
        with monkeypatch.context() as fault:
            wrong_time = replace(time, decisions=entries)
            fault.setattr(Timekeeping, "register", lambda self, request: wrong_time)
            with pytest.raises(ValueError, match="регистрация"):
                _prepare(state, actor, plan)
    with monkeypatch.context() as fault:
        wrong = AidConditions(replace(entry.position, number=2), "Бор", Coins(5))
        fault.setattr(Government, "bind", lambda self, decision: wrong)
        with pytest.raises(ValueError, match="Условия"):
            _prepare(state, actor, plan)
    with monkeypatch.context() as fault:
        excess = SpendingLimit(entry.position, Coins(6))
        fault.setattr(Finance, "authorize", lambda self, source, limit: excess)
        with pytest.raises(ValueError, match="Предел"):
            _prepare(state, actor, plan)
    assert state == open_g1(START)


def test_decision_prefix(monkeypatch: pytest.MonkeyPatch) -> None:
    # WP02-R06. Несколько старых решений отличают весь префикс от последнего.
    base = open_g1(START)
    actor = base.government.crown
    plan = AidPlan(PlanKey(base.time.opening), actor, "Бор", Coins(5))
    clock = base.time
    for origin in (b"previous", b"second"):
        opening = replace(clock.opening, origin=origin)
        clock = replace(clock, opening=opening).register(replace(plan, key=PlanKey(opening)))
    state = replace(base, time=replace(base.time, decisions=clock.decisions))
    normal = _prepare(state, actor, plan).time
    assert normal.decisions[:-1] == clock.decisions
    first, second, last = normal.decisions
    changed = replace(first, request=replace(first.request, limit=Coins(6)))
    wrong = replace(normal, decisions=(changed, second, last))

    def forbidden(*args: object) -> None:
        pytest.fail("После подмены префикса дошли до B.04")

    monkeypatch.setattr(Timekeeping, "register", lambda self, request: wrong)
    monkeypatch.setattr(Government, "bind", forbidden)
    with pytest.raises(ValueError, match="префикс"):
        _prepare(state, actor, plan)
    assert state.time.decisions == clock.decisions
    assert first.request.limit == Coins(5)
