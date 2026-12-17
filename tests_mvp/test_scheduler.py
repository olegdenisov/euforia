"""ORDER, BOUND. Наблюдение вызовов и чтений независимо от таблицы G1."""

from dataclasses import replace
from typing import Any

import pytest

from euforia import scheduler
from euforia.g1 import (
    Account,
    AidConditions,
    AidPlan,
    Campaign,
    Continuation,
    CrownSummary,
    Finance,
    FoodFact,
    FoodRecord,
    Government,
    Market,
    Population,
    Stocks,
    Timekeeping,
    YearReport,
)
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.quantities import Coins
from euforia.scheduler import G1Order
from euforia.simulation import State, _prepare_year, open_g1

START = StartKey(CampaignId(7))


@pytest.mark.parametrize("limit,sales", [(0, 0), (5, 1), (6, 2), (12, 4)])
def test_calls_and_reads(monkeypatch: pytest.MonkeyPatch, limit: int, sales: int) -> None:
    base = open_g1(START)
    actor = base.government.crown
    plan = AidPlan(PlanKey(base.time.opening), actor, "Бор", Coins(limit))
    calls: list[str] = []
    sections: dict[str, set[str]] = {}
    reads: dict[str, set[str]] = {}
    active = ""
    point = ""

    def enter(order: G1Order, name: str) -> None:
        nonlocal point
        original_enter(order, name)
        point = name
        calls.append(name)

    def trace(owner: type, name: str) -> None:
        method = getattr(owner, name)
        key = f"{owner.__name__}.{name}"

        def observe(*args: object) -> Any:
            nonlocal active
            previous, active = active, key
            calls.append(key)
            try:
                return method(*args)
            finally:
                active = previous

        guard.setattr(owner, name, observe)

    def watch(owner: type) -> None:
        def read(instance: object, field: str) -> Any:
            if field in vars(owner)["__slots__"]:
                if instance is plan:
                    assert point == "B.01"
                if owner is State:
                    sections.setdefault(point, set()).add(field)
                if active and point in ("H.03", "H.04", "A2.01", "A2.04", "H.06"):
                    reads.setdefault(active, set()).add(f"{owner.__name__}.{field}")
            return object.__getattribute__(instance, field)

        guard.setattr(owner, "__getattribute__", read)

    original_enter = G1Order.enter
    with monkeypatch.context() as guard:
        guard.setattr(G1Order, "enter", enter)
        for owner, names in (
            (Government, "require_right require_plan approve bind"),
            (Finance, "check_budget authorize reserve request pay release"),
            (Market, "check_offer quote sell close"),
            (Stocks, "deliver consume"),
            (Population, "measure"),
            (CrownSummary, "record"),
            (Timekeeping, "register next_opening close_year"),
            (Campaign, "continue_g1"),
            (FoodRecord, "summarize"),
            (YearReport, "deliver finish"),
            (G1Order, "finish"),
        ):
            for name in names.split():
                trace(owner, name)
        for section in (
            State, AidPlan, Government, Finance, Market, Stocks, Population, Campaign, Timekeeping,
            CrownSummary, FoodRecord, FoodFact, AidConditions, Continuation, YearReport,
        ):
            watch(section)
        _prepare_year(base, actor, plan)

    unit = [
        "Finance.request", "Market.quote", "Market.sell", "Market.check_offer",
        "Finance.pay", "Stocks.deliver",
    ]
    assert calls == [
        "B.01", "Government.require_right", "Government.require_plan", "Finance.check_budget",
        "Government.approve", "Timekeeping.register",
        "B.04", "Government.bind", "Finance.authorize",
        "F.01", "Market.check_offer", "Finance.reserve", "Finance.check_budget",
        *(unit * sales),
        "Finance.request", "F.02", "Finance.release", "Market.close", "Market.check_offer",
        "G.03", "Stocks.consume", "Population.measure", "CrownSummary.record",
        "H.03", "Campaign.continue_g1", "H.04", "FoodRecord.summarize",
        "A2.01", "Timekeeping.next_opening", "A2.04", "YearReport.deliver",
        "H.06", "YearReport.finish", "Timekeeping.close_year", "G1Order.finish",
    ]
    assert sections == {
        "B.01": {"government", "time", "campaign", "finance"},
        "B.04": {"government", "finance"},
        "F.01": {"time", "campaign", "government", "information", "finance", "market", "stocks", "population"},
        "G.03": {"time", "campaign", "government", "information", "finance", "market", "stocks", "population"},
        "H.03": {"campaign", "time"},
        "H.04": {"campaign"},
        "A2.01": {"time"},
        "A2.04": {"government", "campaign", "market", "information"},
        "H.06": {"time", "campaign", "government", "population", "stocks", "finance", "market", "information"},
    }
    assert reads == {
        "Campaign.continue_g1": {"FoodFact.year", "FoodFact.group", "Campaign.townspeople"},
        "FoodRecord.summarize": {
            "AidConditions.source", "AidConditions.limit", "FoodRecord.fact", "FoodFact.source",
            "Continuation.fact", "Continuation.treasury",
        },
        "Timekeeping.next_opening": {
            "Timekeeping.year", "Timekeeping.closed_years", "Timekeeping.decisions",
            "Timekeeping.opening", "Continuation.year", "Continuation.fact",
            "Continuation.treasury", "FoodFact.source", "YearReport.food",
            "YearReport.treasury", "FoodRecord.fact", "FoodFact.year",
        },
        "YearReport.deliver": {
            "YearReport.food", "FoodRecord.before", "CrownSummary.province",
            "CrownSummary.initial_need", "YearReport.treasury",
        },
        "YearReport.finish": {
            "YearReport.food", "YearReport.treasury", "FoodRecord.before",
            "CrownSummary.report", "CrownSummary.treasury", "CrownSummary.crown",
            "CrownSummary.province", "CrownSummary.price", "CrownSummary.initial_need",
            "CrownSummary.year", "CrownSummary.opening", "FoodRecord.fact", "FoodFact.year",
        },
        "Timekeeping.close_year": {
            "Timekeeping.closed_years", "Timekeeping.year", "Timekeeping.decisions",
            "CrownSummary.opening", "CrownSummary.year", "CrownSummary.report",
            "YearReport.food", "FoodRecord.fact", "FoodFact.source",
        },
    }


@pytest.mark.parametrize("previous,limit", [(5, 5), (5, 10), (0, 5), (0, 10)])
def test_future_finance(monkeypatch: pytest.MonkeyPatch, previous: int, limit: int) -> None:
    base = open_g1(START)
    actor = base.government.crown
    plan = AidPlan(PlanKey(base.time.opening), actor, "Бор", Coins(limit))
    later = _prepare_year(base, actor, replace(plan, limit=Coins(previous))).state
    mixed = replace(base, finance=later.finance)
    foreign = open_g1(StartKey(CampaignId(8)))
    other = foreign.government.crown
    partial = replace(base, finance=replace(later.finance, reservation=None))

    def forbidden(*args: object) -> None:
        pytest.fail("Недопустимый источник дошёл до чтения или исполнения")

    with monkeypatch.context() as guard:
        for field in ("treasury", "artel", "commune"):
            guard.setattr(Finance, field, property(forbidden))
        guard.setattr(Account, "balance", property(forbidden))
        guard.setattr(Finance, "check_budget", forbidden)
        guard.setattr(Timekeeping, "register", forbidden)
        guard.setattr(Finance, "authorize", forbidden)
        with pytest.raises(ValueError, match="основание Д"):
            _prepare_year(mixed, actor, plan)
        with pytest.raises(ValueError, match="основание Д"):
            _prepare_year(partial, actor, plan)
        guard.setattr(State, "finance", property(forbidden))
        with pytest.raises(PermissionError):
            _prepare_year(mixed, other, plan)
        with pytest.raises(PermissionError):
            _prepare_year(mixed, actor, replace(plan, author=other))
    with monkeypatch.context() as guard:
        guard.setattr(Account, "balance", property(forbidden))
        guard.setattr(Finance, "check_budget", forbidden)
        with pytest.raises(ValueError, match="кампании"):
            _prepare_year(replace(base, finance=foreign.finance), actor, plan)
    assert mixed == replace(open_g1(START), finance=later.finance)
    assert base == open_g1(START) and base.time.cursor == 0
    assert _prepare_year(base, actor, plan) == _prepare_year(open_g1(START), actor, plan)


def test_future_price(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = AidPlan(PlanKey(base.time.opening), base.government.crown, "Бор", Coins(5))
    future = _prepare_year(base, plan.author, plan).state.summary()
    assert future.price == base.information.price
    wrong = replace(base, information=future)

    def forbidden(*args: object) -> None:
        pytest.fail("Цена прочитана до проверки происхождения")

    with monkeypatch.context() as fault:
        fault.setattr(CrownSummary, "price", property(forbidden))
        fault.setattr(Finance, "reserve", forbidden)
        with pytest.raises(ValueError, match="A1"):
            _prepare_year(wrong, plan.author, plan)
    assert base == open_g1(START)


def test_wrong_dependencies(monkeypatch: pytest.MonkeyPatch) -> None:
    base = open_g1(START)
    plan = AidPlan(PlanKey(base.time.opening), base.government.crown, "Бор", Coins(5))

    def forbidden(*args: object) -> None:
        pytest.fail("Расчёт начат до проверки зависимостей")

    monkeypatch.setattr(Timekeeping, "register", forbidden)
    with monkeypatch.context() as fault:
        fault.setitem(scheduler._SOURCES, "H.03", ("A2.04",))
        with pytest.raises(ValueError, match="A2.04 → H.03"):
            _prepare_year(base, plan.author, plan)
    monkeypatch.delitem(scheduler._SOURCES, "F.02")
    with pytest.raises(ValueError, match="F.02"):
        _prepare_year(base, plan.author, plan)
    assert base == open_g1(START)


@pytest.mark.parametrize("fault", ["omit", "repeat", "swap", "unfinished"])
def test_order_fault(monkeypatch: pytest.MonkeyPatch, fault: str) -> None:
    base = open_g1(START)
    plan = AidPlan(PlanKey(base.time.opening), base.government.crown, "Бор", Coins(5))
    original = G1Order.enter

    def change(order: G1Order, point: str) -> None:
        if point == "H.04":
            if fault == "omit":
                return
            if fault == "repeat":
                original(order, point)
            if fault == "swap":
                original(order, "A2.01")
        if point == "H.06" and fault == "unfinished":
            return
        original(order, point)

    monkeypatch.setattr(G1Order, "enter", change)
    with pytest.raises(ValueError, match="порядок|Неполный"):
        _prepare_year(base, plan.author, plan)
    assert base == open_g1(START)
