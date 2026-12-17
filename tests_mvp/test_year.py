"""TIME, LEDGER, VIEW, COMMIT. Полная приватная граница VS1."""

from copy import deepcopy
from dataclasses import fields, replace
from typing import Any

import pytest

from euforia import simulation
from euforia.application import Draft, check_draft, confirm
from euforia.g1 import (
    Account,
    AidConditions,
    AidPlan,
    Campaign,
    Decision,
    Finance,
    FoodRecord,
    Position,
    Timekeeping,
    YearReport,
)
from euforia.identity import CampaignId, Opening, PlanKey, StartKey, Version
from euforia.quantities import Coins, Measures, PricePerMeasure
from euforia.simulation import State, _prepare, _prepare_year, open_g1

START = StartKey(CampaignId(7))


def choice(state: State, limit: int = 5) -> AidPlan:
    return AidPlan(PlanKey(state.time.opening), state.government.crown, "Бор", Coins(limit))


@pytest.mark.parametrize(
    "limit,bought,spent,released,left,missing,affordable",
    [
        (0, 0, 0, 0, 12, 4, 4),
        (5, 1, 3, 2, 9, 3, 3),
        (6, 2, 6, 0, 6, 2, 2),
        (12, 4, 12, 0, 0, 0, 0),
    ],
)
def test_year_table(
    limit: int, bought: int, spent: int, released: int, left: int, missing: int, affordable: int,
) -> None:
    base = open_g1(START)
    plan = choice(base, limit)
    candidate = _prepare_year(base, plan.author, plan)
    result = candidate.state
    time, funds, market, stocks = result.time, result.finance, result.market, result.stocks
    position = Position(base.time.opening, 1)
    assert (time.year, time.closed_years, time.cursor) == (2, 1, 1)
    assert time.opening == Opening(Version(START.root.branch, 1), b"VS1/G1/1/A2")
    assert time.decisions == (Decision(position, choice(open_g1(START), limit)),)
    assert candidate.conditions == AidConditions(position, "Бор", Coins(limit))
    assert result.campaign == base.campaign and result.government == base.government
    assert result.population == base.population
    assert funds.treasury.balance == Coins(left)
    assert funds.spent == funds.commune.balance == Coins(spent)
    assert funds.artel.balance == funds.reserved == Coins(0)
    assert funds.released == Coins(released)
    assert market.sales == funds.payments == stocks.deliveries
    assert len(market.sales) == bought and market.closed
    assert market.remaining == stocks.free == Measures(missing)
    assert stocks.use is not None and stocks.use.quantity == Measures(bought)
    assert stocks.ration == Measures(0)

    view = result.summary()
    assert view.year == 2 and view.opening == time.opening
    assert view.treasury == candidate.continuation.treasury == Coins(left)
    assert view.price == PricePerMeasure(3) and view.affordable == Measures(affordable)
    assert view.initial_need == Measures(4)
    report = view.report
    assert report is not None and report.food.before == base.summary()
    assert report.limit == plan.limit and report.food.spent == Coins(spent)
    assert report.seller == base.campaign.farmers.group
    assert report.food.delivered == Measures(bought)
    assert report.stop_reason == ("Нужда покрыта" if limit == 12 else "Лимита не хватает на целую меру")
    fact = report.food.fact
    assert fact == candidate.continuation.fact and fact.source == position
    assert fact.year == candidate.continuation.year == 1
    assert fact.group == base.campaign.townspeople.group
    assert fact.consumed == Measures(bought) and fact.deficit == Measures(missing)
    assert base == open_g1(START)
    del candidate, result
    assert _prepare_year(base, plan.author, plan) == _prepare_year(open_g1(START), plan.author, plan)


def test_next_choice(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    with pytest.raises(ValueError):
        _prepare_year(base, plan.author, choice(base, 13))
    result = _prepare_year(base, plan.author, plan).state
    before = _prepare_year(base, plan.author, plan).state
    with pytest.raises(ValueError):
        _prepare(result, plan.author, plan)
    with pytest.raises(ValueError):
        _prepare(result, plan.author, choice(result, 10))
    with pytest.raises(ValueError):
        result.time.close_year(result.time.opening, result.information)

    def forbidden(*args: object) -> None:
        pytest.fail("Повторное закрытие")

    monkeypatch.setattr(Timekeeping, "close_year", forbidden)
    view = result.summary()
    assert view == result.summary()
    assert view.report is not None
    object.__setattr__(view.report.food.spent, "value", 999)
    assert result == before
    for limit in (5, 9):
        next_plan = choice(result, limit)
        second = _prepare(result, plan.author, next_plan)
        assert second.time.decisions == (
            *before.time.decisions, Decision(Position(result.time.opening, 2), next_plan),
        )
        assert second.base == before
    assert result == before and base == open_g1(START)


@pytest.mark.parametrize("entry", ["check_draft", "confirm", "prepare"])
def test_next_finance_source(monkeypatch: pytest.MonkeyPatch, entry: str) -> None:
    base = open_g1(START)
    actor = base.government.crown
    result = _prepare_year(base, actor, choice(base, 5)).state
    zero = _prepare_year(base, actor, choice(base, 0)).state
    same_cash = _prepare_year(base, actor, choice(base, 4)).state
    assert same_cash.time.opening == result.time.opening
    assert same_cash.finance.treasury == result.finance.treasury

    def attempt(state: State, limit: int) -> None:
        plan = choice(state, limit)
        draft = Draft(plan.key, actor, plan.province, limit)
        if entry == "check_draft":
            check_draft(state, actor, draft)
        elif entry == "confirm":
            assert confirm(state, actor, draft) == plan
        else:
            assert _prepare(state, actor, plan).ceiling.amount == plan.limit

    def forbidden(*args: object) -> None:
        pytest.fail("Закрытая касса или преждевременное чтение бюджета, регистрация, авторизация")

    repeat = _prepare_year(base, actor, choice(base, 5)).state
    copied = deepcopy(result.finance)
    monkeypatch.setattr(Finance, "commune", property(forbidden))
    monkeypatch.setattr(Finance, "artel", property(forbidden))
    attempt(zero, 12)
    for funds in (result.finance, copied, repeat.finance):
        attempt(replace(result, finance=funds), 9)
    with pytest.raises(ValueError, match="превышает"):
        attempt(result, 10)

    monkeypatch.setattr(Account, "balance", property(forbidden))
    monkeypatch.setattr(Finance, "check_budget", forbidden)
    monkeypatch.setattr(Timekeeping, "register", forbidden)
    monkeypatch.setattr(Finance, "authorize", forbidden)
    for source in (base, zero, same_cash):
        for limit in (0, 10):
            with pytest.raises(ValueError):
                attempt(replace(result, finance=source.finance), limit)


def test_next_finance_evidence(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    actor = base.government.crown
    result = _prepare_year(base, actor, choice(base, 5)).state
    plan = choice(result)
    funds = result.finance
    sale, = funds.payments
    other = Position(base.time.opening, 2)
    assert funds.reservation is not None
    invalid = (
        replace(funds, reservation=replace(funds.reservation, source=other)),
        replace(funds, released=None),
        replace(funds, released=Coins(1)),
        replace(funds, payments=(), released=Coins(5)),
        replace(funds, payments=(replace(sale, source=other),)),
        replace(funds, payments=(replace(sale, payee=sale.payer),)),
        replace(funds, payments=(replace(sale, price=PricePerMeasure(2)),)),
    )

    def forbidden(*args: object) -> None:
        pytest.fail("Несогласованная Д дошла до бюджета")

    monkeypatch.setattr(Finance, "check_budget", forbidden)
    with pytest.raises(ValueError):
        _prepare(replace(result, finance=replace(funds, treasury=base.finance.treasury)), actor, plan)
    monkeypatch.setattr(Account, "balance", property(forbidden))
    for wrong in invalid:
        with pytest.raises(ValueError):
            _prepare(replace(result, finance=wrong), actor, plan)
    decision, = result.time.decisions
    for wrong_decision in (
        replace(decision, position=other),
        replace(decision, request=replace(decision.request, key=plan.key)),
        replace(decision, request=choice(base, 4)),
    ):
        time = replace(result.time, decisions=(wrong_decision,))
        with pytest.raises(ValueError):
            _prepare(replace(result, time=time), actor, plan)
    for time in (replace(result.time, decisions=()), replace(result.time, year=1)):
        with pytest.raises(ValueError):
            _prepare(replace(result, time=time), actor, plan)


def test_old_limit_at_next_choice(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    first = choice(base)
    result = _prepare_year(base, first.author, first).state
    plan = choice(result)
    normal = result.time.register(plan)
    old, last = normal.decisions
    changed = replace(old, request=replace(old.request, limit=Coins(6)))
    wrong = replace(normal, decisions=(changed, last))
    monkeypatch.setattr(Timekeeping, "register", lambda self, request: wrong)
    with pytest.raises(ValueError, match="префикс"):
        _prepare(result, plan.author, plan)
    assert result.time.decisions == (old,) and old.request == first
    assert base == open_g1(START)


def test_wrong_start() -> None:
    base = open_g1(START)
    clock = base.time
    changed = replace(clock.opening, origin=b"foreign")
    for time in (
        replace(clock, year=2), replace(clock, closed_years=1), replace(clock, opening=changed),
        replace(clock, opening=replace(changed, version=Version(START.root.branch, 1))),
    ):
        state = replace(base, time=time)
        plan = choice(state)
        with pytest.raises(ValueError, match="A1"):
            _prepare_year(state, plan.author, plan)
    assert base == open_g1(START)


def test_missing_or_changed_flows(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    food = simulation._prepare_food(base, plan.author, plan)
    aid, record = food.aid, food.information
    sale, = aid.market.sales
    sales = (replace(sale, payee=base.finance.artel.id),)
    swapped = replace(
        aid, market=replace(aid.market, sales=sales),
        finance=replace(aid.finance, payments=sales), stocks=replace(aid.stocks, deliveries=sales),
    )
    for wrong in (
        replace(food, accepted=replace(food.accepted, time=base.time)),
        replace(food, stocks=replace(food.stocks, use=None)),
        replace(food, aid=replace(aid, finance=replace(aid.finance, payments=()))),
        replace(food, aid=swapped, stocks=replace(food.stocks, deliveries=sales)),
        replace(food, information=replace(record, spent=Coins(4))),
        replace(food, aid=replace(aid, stop_reason="Нужда покрыта")),
        replace(food, stocks=replace(food.stocks, free=Measures(0))),
        replace(food, aid=replace(aid, finance=replace(aid.finance, released=None))),
    ):
        with monkeypatch.context() as fault:
            fault.setattr(simulation, "_prepare_food", lambda *args, **kw: wrong)
            with pytest.raises(ValueError, match="пакет|сторона|поток"):
                _prepare_year(base, plan.author, plan)
        assert base == open_g1(START)


def test_owner_boundaries() -> None:
    base = open_g1(START)
    plan = choice(base)
    candidate = _prepare_year(base, plan.author, plan)
    outcome, view = candidate.continuation, candidate.state.summary()
    report = view.report
    assert report is not None
    with pytest.raises(ValueError):
        base.campaign.continue_g1(2, outcome.fact, outcome.treasury)
    with pytest.raises(ValueError):
        report.food.summarize(candidate.conditions, outcome, report.seller, "")
    with pytest.raises(ValueError):
        base.time.next_opening(outcome, report)
    with pytest.raises(ValueError):
        report.finish(replace(view, report=None))


END = {
    "continue_g1": Campaign,
    "summarize": FoodRecord,
    "next_opening": Timekeeping,
    "deliver": YearReport,
    "finish": YearReport,
    "close_year": Timekeeping,
}


@pytest.mark.parametrize("point", list(END))
def test_discard_year(monkeypatch: pytest.MonkeyPatch, point: str) -> None:
    base = open_g1(START)
    plan = choice(base)
    expected = _prepare_year(open_g1(START), plan.author, plan)
    owner = END[point]
    method = getattr(owner, point)

    def interrupt(*args: object) -> None:
        method(*args)
        assert base == open_g1(START)
        raise RuntimeError(point)

    with monkeypatch.context() as fault:
        fault.setattr(owner, point, interrupt)
        with pytest.raises(RuntimeError, match=point):
            _prepare_year(base, plan.author, plan)
    assert base == open_g1(START)
    assert _prepare_year(base, plan.author, plan) == expected
    assert base == open_g1(START)


def test_incomplete_year(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    candidate = _prepare_year(base, plan.author, plan)
    result = candidate.state
    time, view = result.time, result.summary()
    opening = time.opening
    report = view.report
    assert report is not None
    wrong_origin = replace(opening, origin=b"alien")
    wrong_version = replace(opening, version=Version(START.root.branch, 2))
    wrong: Any
    for name, wrong in (
        ("continue_g1", None),
        ("continue_g1", replace(candidate.continuation, year=2)),
        ("summarize", None),
        ("summarize", replace(report, limit=Coins(6))),
        ("next_opening", (1, opening)),
        ("next_opening", (2, wrong_origin)),
        ("next_opening", (2, wrong_version)),
        ("deliver", replace(view, report=None)),
        ("deliver", replace(view, opening=wrong_origin)),
        ("finish", None),
        ("finish", replace(view, price=PricePerMeasure(2))),
        ("close_year", None),
        ("close_year", replace(time, decisions=())),
        ("close_year", replace(time, year=3)),
        ("close_year", replace(time, opening=wrong_version)),
        ("close_year", replace(time, closed_years=2)),
    ):
        with monkeypatch.context() as fault:
            fault.setattr(END[name], name, lambda *args: wrong)
            with pytest.raises(ValueError):
                _prepare_year(base, plan.author, plan)
        assert base == open_g1(START)

    assemble = simulation._YearCandidate
    for section in fields(State):
        def omit(*args: Any) -> Any:
            package = assemble(*args)
            change: dict[str, Any] = {section.name: None}
            partial = replace(package.state, **change)
            return replace(package, state=partial)

        with monkeypatch.context() as fault:
            fault.setattr(simulation, "_YearCandidate", omit)
            with pytest.raises(ValueError, match="Неполная граница"):
                _prepare_year(base, plan.author, plan)
        assert base == open_g1(START)


def reject_result(
    monkeypatch: pytest.MonkeyPatch, owner: Any, method: str, wrong: Any,
) -> None:
    base = open_g1(START)
    plan = choice(base)
    original = getattr(owner, method)

    def substitute(*args: Any, **kwargs: Any) -> Any:
        original(*args, **kwargs)
        return wrong

    with monkeypatch.context() as fault:
        fault.setattr(owner, method, substitute)
        with pytest.raises(ValueError):
            _prepare_year(base, plan.author, plan)
    assert base == open_g1(START) and base.time.cursor == 0
    assert _prepare_year(base, plan.author, plan) == _prepare_year(open_g1(START), plan.author, plan)


@pytest.mark.parametrize("limit,other", [(5, 4), (5, 3), (0, 2), (6, 8)])
def test_decision_substitution(monkeypatch: pytest.MonkeyPatch, limit: int, other: int) -> None:
    base = open_g1(START)
    plan = choice(base, limit)
    prepare = simulation._prepare_food
    substitute = prepare(base, plan.author, choice(base, other))
    expected = _prepare_year(open_g1(START), plan.author, plan)

    def cross(*args: Any, **kwargs: Any) -> simulation._FoodCandidate:
        real = prepare(*args, **kwargs)
        assert real.accepted.time.decisions[-1].request == plan
        assert real.stocks == substitute.stocks and real.information == substitute.information
        assert real.aid.market == substitute.aid.market
        assert real.aid.finance.treasury == substitute.aid.finance.treasury
        assert real.aid.finance.commune == substitute.aid.finance.commune
        return replace(
            real, accepted=substitute.accepted,
            aid=replace(real.aid, finance=substitute.aid.finance),
        )

    with monkeypatch.context() as fault:
        fault.setattr(simulation, "_prepare_food", cross)
        with pytest.raises(ValueError, match="пакет"):
            _prepare_year(base, plan.author, plan)
    assert base == open_g1(START) and base.time.cursor == 0
    assert _prepare_year(base, plan.author, plan) == expected


def test_decision_fields(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    food = simulation._prepare_food(base, plan.author, plan)
    time = food.accepted.time
    decision, = time.decisions
    actor = plan.author
    for change in (
        replace(plan, key=PlanKey(replace(time.opening, origin=b"other"))),
        replace(plan, author=replace(actor, ruler=replace(actor.ruler, revision=2))),
        replace(plan, author=replace(actor, mandate=replace(actor.mandate, revision=2))),
        replace(plan, province="Пойма"),
        replace(plan, limit=Coins(4)),
    ):
        altered = replace(time, decisions=(replace(decision, request=change),))
        wrong = replace(food, accepted=replace(food.accepted, time=altered))
        reject_result(monkeypatch, simulation, "_prepare_food", wrong)
    moved = replace(decision, position=Position(time.opening, 2))
    altered = replace(time, decisions=(moved,))
    wrong = replace(food, accepted=replace(food.accepted, time=altered))
    reject_result(monkeypatch, simulation, "_prepare_food", wrong)


def test_food_dates(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    food = simulation._prepare_food(base, plan.author, plan)
    record, stocks = food.information, food.stocks
    assert stocks.use is not None
    invalid: Any
    for invalid in (True, 1.0, 0, -1, 2):
        bad_stocks = replace(stocks, use=replace(stocks.use, year=invalid))
        bad_fact = replace(record, fact=replace(record.fact, year=invalid))
        bad_before = replace(record, before=replace(record.before, year=invalid))
        for wrong in (
            replace(food, stocks=bad_stocks),
            replace(food, information=bad_fact),
            replace(food, information=bad_before),
            replace(food, stocks=bad_stocks, information=bad_fact),
            replace(food, accepted=replace(food.accepted, time=replace(food.accepted.time, year=invalid))),
        ):
            reject_result(monkeypatch, simulation, "_prepare_food", wrong)


def test_calendar_types(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = choice(base)
    result = _prepare_year(base, plan.author, plan)
    outcome, state = result.continuation, result.state
    time, view = state.time, state.information
    report = view.report
    assert report is not None and state.stocks.use is not None
    floating: Any = 2.0
    bad_time = replace(time, year=floating)
    bad_count = replace(time, closed_years=True)
    bad_view = replace(view, year=floating)
    bad_fact = replace(outcome.fact, year=True)
    bad_report = replace(report, food=replace(report.food, fact=bad_fact))
    bad_outcome = replace(outcome, year=True, fact=bad_fact)
    bad_stocks = replace(state.stocks, use=replace(state.stocks.use, year=True))
    for name, value in (
        ("continue_g1", replace(outcome, year=True)),
        ("continue_g1", replace(outcome, fact=bad_fact)),
        ("summarize", bad_report),
        ("next_opening", (floating, time.opening)),
        ("deliver", bad_view),
        ("deliver", replace(view, report=bad_report)),
        ("finish", bad_view),
        ("close_year", bad_time),
        ("close_year", bad_count),
    ):
        reject_result(monkeypatch, END[name], name, value)

    for wrong in (
        replace(result, state=replace(state, time=bad_time)),
        replace(result, state=replace(state, time=bad_count)),
        replace(result, state=replace(state, information=bad_view)),
        replace(result, state=replace(state, stocks=bad_stocks)),
        replace(result, continuation=replace(outcome, year=True)),
        replace(result, continuation=replace(outcome, fact=bad_fact)),
        replace(result, state=replace(state, information=replace(view, report=bad_report))),
        replace(result, continuation=bad_outcome, state=replace(
            state, time=replace(bad_time, closed_years=True), stocks=bad_stocks,
            information=replace(bad_view, report=bad_report),
        )),
    ):
        reject_result(monkeypatch, simulation, "_YearCandidate", wrong)


def test_start_counters() -> None:
    base = open_g1(START)
    plan = choice(base)
    invalid: Any
    for invalid in (True, 1.0, -1, 0):
        with pytest.raises(ValueError):
            Position(base.time.opening, invalid)
        with pytest.raises(ValueError):
            _prepare_year(replace(base, time=replace(base.time, year=invalid)), plan.author, plan)
    for invalid in (False, 0.0, -1):
        with pytest.raises(ValueError):
            _prepare_year(replace(base, time=replace(base.time, closed_years=invalid)), plan.author, plan)
    assert base == open_g1(START) and base.time.cursor == 0
