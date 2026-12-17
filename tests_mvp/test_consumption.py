"""LEDGER и VIEW. Условие G1, доставка, расход пайка и факт G.03."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.g1 import (
    AidPlan,
    CrownSummary,
    Finance,
    FoodFact,
    FoodRecord,
    Population,
    Position,
    RationUse,
    Stocks,
)
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.operations import consume_food
from euforia.quantities import Coins, Measures
from euforia.simulation import _prepare_aid, _prepare_food, open_g1

START = StartKey(CampaignId(7))


def choice(limit: int) -> AidPlan:
    view = open_g1(START).summary()
    return AidPlan(PlanKey(view.opening), view.crown, "Бор", Coins(limit))


@pytest.mark.parametrize(
    "limit,delivered,spent,eaten,deficit",
    [(0, 0, 0, 0, 4), (5, 1, 3, 1, 3), (6, 2, 6, 2, 2), (12, 4, 12, 4, 0)],
)
def test_consumption_table(
    limit: int, delivered: int, spent: int, eaten: int, deficit: int,
) -> None:
    state = open_g1(START)
    plan = choice(limit)
    result = _prepare_food(state, plan.author, plan)
    before, after = result.aid.stocks, result.stocks
    people = state.campaign.townspeople
    position = Position(state.time.opening, 1)
    assert before.ration == Measures(delivered) and before.use is None
    assert after.use == RationUse(position, 1, people.group, people.household, Measures(eaten))
    assert after.ration == Measures(0) and after.free == before.free
    assert after.free.value + eaten == 4
    record = result.information
    assert record.before == state.summary() and record.before.initial_need == Measures(4)
    assert record.delivered == Measures(delivered) and record.spent == Coins(spent)
    assert record.fact == FoodFact(position, 1, people.group, Measures(eaten), Measures(deficit))
    assert result.accepted.time.cursor == 1 and result.accepted.time.closed_years == 0
    with pytest.raises(ValueError, match="Повторное"):
        after.consume(position, 1, people)
    if after.deliveries:
        with pytest.raises(ValueError, match="уже списан"):
            after.deliver(after.deliveries[0])
    assert state == open_g1(START)


def test_read_food_twice(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    plan = choice(5)
    result = _prepare_food(state, plan.author, plan)

    def forbidden(*args: object) -> None:
        pytest.fail("Повторная операция при чтении")

    for owner, method in (
        (Finance, "pay"), (Stocks, "deliver"), (Stocks, "consume"),
        (Population, "measure"), (CrownSummary, "record"),
    ):
        monkeypatch.setattr(owner, method, forbidden)
    for _ in range(2):
        info = result.information
        assert info.before == state.summary()
        assert info.fact.deficit == Measures(3) and info.spent == Coins(3)
        assert result.stocks.free == Measures(3)
    assert state == open_g1(START)


def test_wrong_food_basis() -> None:
    state = open_g1(START)
    plan = choice(5)
    candidate = _prepare_aid(state, plan.author, plan)
    aid = candidate.aid
    source = candidate.accepted.conditions.source
    people = state.campaign.townspeople
    wrong = replace(source, number=2)
    with pytest.raises(ValueError):
        aid.stocks.consume(wrong, 1, people)
    for invalid in (
        replace(aid, market=replace(aid.market, closed=False)),
        replace(aid, stocks=replace(aid.stocks, deliveries=())),
        replace(aid, stocks=replace(aid.stocks, ration=Measures(2))),
    ):
        with pytest.raises(ValueError):
            consume_food(source, 1, people, state.population, state.information, invalid)
    use = RationUse(source, 1, people.group, people.household, Measures(1))
    for bad in (
        replace(use, year=2), replace(use, source=wrong),
        replace(use, group=state.campaign.farmers.group), replace(use, quantity=Measures(5)),
    ):
        with pytest.raises(ValueError):
            state.population.measure(source, 1, bad)
    for view in (
        replace(state.information, year=2),
        replace(state.information, opening=open_g1(StartKey(CampaignId(8))).time.opening),
        replace(state.information, initial_need=Measures(3)),
    ):
        with pytest.raises(ValueError):
            consume_food(source, 1, people, state.population, view, aid)
    assert state == open_g1(START)


def test_incomplete_consumption(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    plan = choice(5)
    measure = Population.measure
    record = CrownSummary.record

    def wrong_deficit(*args: Any) -> FoodFact:
        return replace(measure(*args), deficit=Measures(4))

    def wrong_delivery(*args: Any) -> FoodRecord:
        return replace(record(*args), delivered=Measures(0))

    for owner, name, wrong in (
        (Stocks, "consume", lambda self, *args: self),
        (Population, "measure", wrong_deficit),
        (CrownSummary, "record", wrong_delivery),
    ):
        with monkeypatch.context() as fault:
            fault.setattr(owner, name, wrong)
            with pytest.raises(ValueError):
                _prepare_food(state, plan.author, plan)
    assert state == open_g1(START)


@pytest.mark.parametrize("point", ["consume", "measure", "record"])
def test_discard_food(monkeypatch: pytest.MonkeyPatch, point: str) -> None:
    state = open_g1(START)
    plan = choice(12)
    owner = {"consume": Stocks, "measure": Population, "record": CrownSummary}[point]
    method = getattr(owner, point)

    def interrupt(*args: object) -> None:
        method(*args)
        raise RuntimeError(point)

    with monkeypatch.context() as fault:
        fault.setattr(owner, point, interrupt)
        with pytest.raises(RuntimeError, match=point):
            _prepare_food(state, plan.author, plan)
    before = open_g1(START)
    assert state == before and state.time.cursor == 0
    result = _prepare_food(state, plan.author, plan)
    assert result == _prepare_food(before, plan.author, plan)
    del result
    assert state == before
