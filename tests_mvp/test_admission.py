"""AID, VIEW. Только допуск G1, до позиции Вр и выдачи помощи."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.application import Draft, check_draft, confirm
from euforia.g1 import AidPlan, Finance
from euforia.identity import CampaignId, PlanKey, Reference, RulerId, StartKey
from euforia.quantities import Coins, Measures
from euforia.simulation import admit, open_g1

START = StartKey(CampaignId(7))


def test_correction_and_cancel() -> None:
    state = open_g1(START)
    before = open_g1(START)
    actor = state.summary().crown
    key = PlanKey(state.time.opening)
    draft = Draft(key, actor, "Бор", 13)
    for check in (check_draft, confirm):
        with pytest.raises(ValueError, match="казну"):
            check(state, actor, draft)
        assert state == before
    draft = replace(draft, limit=5)
    check_draft(state, actor, draft)
    assert confirm(state, actor, None) is None
    assert confirm(state, actor, draft) == AidPlan(key, actor, "Бор", Coins(5))
    assert state.time.cursor == 0
    assert state.finance.treasury.balance == Coins(12)
    assert state == before


def test_budget_boundaries() -> None:
    state = open_g1(START)
    actor = state.summary().crown
    for budget in range(13):
        treasury = replace(state.finance.treasury, balance=Coins(budget))
        finance = replace(state.finance, treasury=treasury)
        for limit in range(14):
            if limit <= budget:
                finance.check_budget(Coins(limit))
            else:
                with pytest.raises(ValueError):
                    finance.check_budget(Coins(limit))
    for limit in (0, 5, 6, 12):
        draft = Draft(PlanKey(state.time.opening), actor, "Бор", limit)
        plan = confirm(state, actor, draft)
        assert plan is not None and plan.limit == Coins(limit)
    assert state == open_g1(START)


def test_invalid_content() -> None:
    state = open_g1(START)
    actor = state.summary().crown
    draft = Draft(PlanKey(state.time.opening), actor, "Бор", -1)
    for check in (check_draft, confirm):
        with pytest.raises(ValueError, match="Отрицательный"):
            check(state, actor, draft)
        bad: Any
        for bad in (True, 5.0, "5", Measures(5), None):
            with pytest.raises(TypeError):
                check(state, actor, replace(draft, limit=bad))
    wrong: Any = {"limit": 5}
    with pytest.raises(TypeError):
        confirm(state, actor, wrong)
    with pytest.raises(TypeError):
        admit(state, actor, wrong)
    assert state == open_g1(START)


def test_full_plan_is_checked() -> None:
    state = open_g1(START)
    actor = state.summary().crown
    key = PlanKey(state.time.opening)
    plan = AidPlan(key, actor, "Бор", Coins(5))
    admit(state, actor, plan)
    stale = PlanKey(replace(key.opening, origin=b"other"))
    foreign = PlanKey(open_g1(StartKey(CampaignId(8))).time.opening)
    for invalid in (
        replace(plan, key=stale),
        replace(plan, key=foreign),
        replace(plan, province="Пойма"),
        replace(plan, limit=Coins(13)),
    ):
        with pytest.raises(ValueError):
            admit(state, actor, invalid)
    wrong: Any = Measures(5)
    with pytest.raises(TypeError):
        admit(state, actor, replace(plan, limit=wrong))
    with pytest.raises(TypeError):
        admit(state, actor, replace(plan, key=wrong))
    assert state == open_g1(START)


def test_right_before_details(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    actor = state.summary().crown
    draft = Draft(PlanKey(state.time.opening), actor, "Бор", 5)

    def forbidden(*args: object) -> None:
        pytest.fail("Проверили бюджет до права")

    monkeypatch.setattr(Finance, "check_budget", forbidden)
    for foreign in (
        replace(actor, ruler=Reference(RulerId(START.root.branch, 2), 1)),
        replace(actor, mandate=replace(actor.mandate, revision=2)),
        open_g1(StartKey(CampaignId(8))).government.crown,
    ):
        with pytest.raises(PermissionError):
            confirm(state, foreign, draft)
        with pytest.raises(PermissionError):
            confirm(state, actor, replace(draft, author=foreign, province="", limit=-1))
        with pytest.raises(PermissionError):
            admit(state, actor, AidPlan(draft.key, foreign, "Бор", Coins(5)))
    revoked = replace(state.government, spending_allowed=False)
    with pytest.raises(PermissionError):
        check_draft(replace(state, government=revoked), actor, draft)
    assert state == open_g1(START)


def test_private_accounts(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    actor = state.summary().crown
    other = open_g1(StartKey(CampaignId(8))).government.crown
    draft = Draft(PlanKey(state.time.opening), actor, "Бор", 5)
    answers = []

    def forbidden(*args: object) -> None:
        pytest.fail("Прочитана закрытая касса")

    for a, b in ((2, 8), (8, 2)):
        finance = replace(
            state.finance,
            commune=replace(state.finance.commune, balance=Coins(a)),
            artel=replace(state.finance.artel, balance=Coins(b)),
        )
        world = replace(state, finance=finance)
        with monkeypatch.context() as guard:
            guard.setattr(Finance, "commune", property(forbidden))
            guard.setattr(Finance, "artel", property(forbidden))
            with pytest.raises(PermissionError) as denied:
                confirm(world, other, replace(draft, limit=13))
            with pytest.raises(ValueError) as excessive:
                confirm(world, actor, replace(draft, limit=13))
            answers.append((
                world.summary(), confirm(world, actor, draft),
                denied.value.args, excessive.value.args,
            ))
    assert answers[0] == answers[1]


def test_wrong_budget_approval(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    actor = state.summary().crown
    draft = Draft(PlanKey(state.time.opening), actor, "Бор", 5)
    monkeypatch.setattr(Finance, "check_budget", lambda self, limit: Coins(6))
    with pytest.raises(ValueError, match="другая сумма"):
        confirm(state, actor, draft)
    assert state == open_g1(START)
