"""AID, CASH, LEDGER. От принятого решения до закрытого предложения."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.g1 import AidPlan, Finance, GrainSale, Market, Stocks
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.operations import execute_aid
from euforia.quantities import Coins, Measures, PricePerMeasure
from euforia.simulation import State, _prepare, _prepare_aid, open_g1

START = StartKey(CampaignId(7))


def plan_for(state: State, limit: int) -> AidPlan:
    return AidPlan(PlanKey(state.time.opening), state.government.crown, "Бор", Coins(limit))


@pytest.mark.parametrize(
    "limit,bought,cost,left,released,unsold",
    [(0, 0, 0, 12, 0, 4), (5, 1, 3, 9, 2, 3), (6, 2, 6, 6, 0, 2), (12, 4, 12, 0, 0, 0)],
)
def test_aid_table(
    limit: int, bought: int, cost: int, left: int, released: int, unsold: int,
) -> None:
    state = open_g1(START)
    plan = plan_for(state, limit)
    candidate = _prepare_aid(state, plan.author, plan)
    accepted, aid = candidate.accepted, candidate.aid
    assert accepted.time.cursor == 1 and accepted.time.decisions[0].request == plan
    assert accepted.ceiling.amount == Coins(limit)
    funds = aid.finance
    assert funds.reservation == accepted.ceiling
    assert funds.spent == funds.commune.balance == Coins(cost)
    assert funds.artel.balance == funds.commune_available_in_f == Coins(0)
    assert funds.treasury.balance == Coins(left)
    assert funds.released == Coins(released) and funds.reserved == Coins(0)
    assert aid.market.closed and aid.market.remaining == aid.stocks.free == Measures(unsold)
    assert aid.stocks.ration == Measures(bought)
    assert aid.market.sales == funds.payments == aid.stocks.deliveries
    assert len(aid.market.sales) == bought
    for number, sale in enumerate(aid.market.sales, 1):
        assert sale == GrainSale(
            accepted.time.decisions[0].position, number, "Бор", state.stocks.seller,
            state.stocks.recipient, state.finance.treasury.id, state.finance.commune.id,
            PricePerMeasure(3),
        )
    assert state == open_g1(START)
    assert candidate == _prepare_aid(state, plan.author, plan)


def test_small_market() -> None:
    base = open_g1(START)
    for count in range(5):
        for price in range(1, 6):
            grain, unit = Measures(count), PricePerMeasure(price)
            state = replace(
                base,
                campaign=replace(base.campaign, free_grain=grain, price=unit),
                stocks=replace(base.stocks, free=grain),
                market=replace(base.market, offered=grain, price=unit),
                information=replace(base.information, price=unit),
            )
            for limit in range(13):
                plan = plan_for(state, limit)
                aid = _prepare_aid(state, plan.author, plan).aid
                # Эталон перебирает все допустимые объёмы без деления.
                n = max(k for k in range(5) if k <= count and k * price <= limit)
                assert aid.stocks.free == aid.market.remaining == Measures(count - n)
                assert aid.stocks.ration == Measures(n)
                assert aid.finance.commune.balance == Coins(n * price)
                assert aid.finance.artel.balance == Coins(0)
                assert aid.finance.treasury.balance == Coins(12 - n * price)
                assert aid.finance.released == Coins(limit - n * price)
                if n == 4:
                    assert aid.stop_reason == "Нужда покрыта"
                elif n == count:
                    assert aid.stop_reason == "Нет предложения"
                else:
                    assert aid.stop_reason == "Лимита не хватает на целую меру"
    state = replace(
        base, campaign=replace(base.campaign, food_need=Measures(1)),
        population=replace(base.population, need=Measures(1)),
        information=replace(base.information, initial_need=Measures(1)),
    )
    plan = plan_for(state, 12)
    aid = _prepare_aid(state, plan.author, plan).aid
    assert aid.stocks.ration == Measures(1) and aid.finance.released == Coins(9)


def test_wrong_basis() -> None:
    state = open_g1(START)
    plan = plan_for(state, 5)
    accepted = _prepare(state, plan.author, plan)
    decision = accepted.time.decisions[0]
    terms, cap = accepted.conditions, accepted.ceiling
    for wrong, ceiling in (
        (replace(terms, limit=Coins(6)), replace(cap, amount=Coins(6))),
        (replace(terms, source=replace(terms.source, number=2)), cap),
        (replace(terms, province="Пойма"), cap),
        (terms, replace(cap, amount=Coins(6))),
    ):
        with pytest.raises(ValueError):
            execute_aid(
                state.campaign, decision, wrong, ceiling,
                state.finance, state.stocks, state.market, state.population,
            )
    for invalid in (
        replace(state, finance=replace(state.finance, commune=state.finance.artel)),
        replace(state, stocks=replace(state.stocks, recipient=state.stocks.seller)),
        replace(state, market=replace(state.market, price=PricePerMeasure(1))),
        replace(state, market=replace(state.market, offered=Measures(5))),
        replace(state, population=replace(state.population, group=state.campaign.farmers.group)),
    ):
        with pytest.raises(ValueError):
            _prepare_aid(invalid, plan.author, plan)
    with pytest.raises(ValueError):
        _prepare_aid(state, plan.author, plan_for(state, 13))
    assert state == open_g1(START)


def test_wrong_payee(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    plan = plan_for(state, 3)
    quote = Market.quote

    def redirect(*args: Any) -> GrainSale:
        return replace(quote(*args), payee=state.finance.artel.id)

    def forbidden(*args: object) -> None:
        pytest.fail("Выдача по чужому платежу")

    with monkeypatch.context() as fault:
        fault.setattr(Market, "quote", redirect)
        fault.setattr(Stocks, "deliver", forbidden)
        with pytest.raises(ValueError, match="основание продажи"):
            _prepare_aid(state, plan.author, plan)

    def wrong_transfer(funds: Finance, sale: GrainSale) -> Finance:
        return replace(
            funds, payments=(sale,), treasury=replace(funds.treasury, balance=Coins(9)),
            artel=replace(funds.artel, balance=Coins(3)),
        )

    monkeypatch.setattr(Finance, "pay", wrong_transfer)
    with pytest.raises(ValueError, match="не согласованы"):
        _prepare_aid(state, plan.author, plan)
    assert state == open_g1(START)


def test_incomplete_exchange(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    plan = plan_for(state, 5)
    for owner, method in (
        (Finance, "reserve"), (Finance, "request"), (Market, "sell"),
        (Finance, "pay"), (Stocks, "deliver"), (Finance, "release"), (Market, "close"),
    ):
        with monkeypatch.context() as fault:
            fault.setattr(owner, method, lambda self, *args: self)
            if method == "request":
                fault.setattr(owner, method, lambda *args: Measures(0))
            with pytest.raises(ValueError):
                _prepare_aid(state, plan.author, plan)
    assert state == open_g1(START)


@pytest.mark.parametrize("point", ["reserve", "sell", "pay", "deliver", "release", "close"])
def test_discard_aid(monkeypatch: pytest.MonkeyPatch, point: str) -> None:
    state = open_g1(START)
    plan = plan_for(state, 6)
    owner = {
        "reserve": Finance, "sell": Market, "pay": Finance, "deliver": Stocks,
        "release": Finance, "close": Market,
    }[point]
    method = getattr(owner, point)
    for stop in range(1, 3 if point in ("sell", "pay", "deliver") else 2):
        calls = 0

        def interrupt(*args: object) -> Any:
            nonlocal calls
            result = method(*args)
            calls += 1
            if calls == stop:
                raise RuntimeError(point)
            return result

        with monkeypatch.context() as fault:
            fault.setattr(owner, point, interrupt)
            with pytest.raises(RuntimeError, match=point):
                _prepare_aid(state, plan.author, plan)
        before = open_g1(START)
        assert state == before and state.time.cursor == 0
        retry = _prepare_aid(state, plan.author, plan)
        assert retry == _prepare_aid(before, plan.author, plan)
        del retry
        assert state == before


def test_owner_order(monkeypatch: pytest.MonkeyPatch) -> None:
    state = open_g1(START)
    calls: list[str] = []

    def observe(owner: type, name: str) -> None:
        method = getattr(owner, name)

        def traced(*args: object) -> Any:
            calls.append(name)
            return method(*args)

        monkeypatch.setattr(owner, name, traced)

    for owner, name in (
        (Finance, "reserve"), (Finance, "request"), (Market, "quote"),
        (Market, "sell"), (Finance, "pay"), (Stocks, "deliver"),
        (Finance, "release"), (Market, "close"),
    ):
        observe(owner, name)
    for limit, count in ((0, 0), (6, 2)):
        calls.clear()
        plan = plan_for(state, limit)
        _prepare_aid(state, plan.author, plan)
        unit = ["request", "quote", "sell", "pay", "deliver"]
        assert calls == ["reserve"] + unit * count + ["request", "release", "close"]
