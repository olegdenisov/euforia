"""LEDGER. Предложение и защищённый паёк в Бору."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.g1 import GrainSale, Position
from euforia.identity import CampaignId, StartKey
from euforia.quantities import Coins, Measures, PricePerMeasure
from euforia.simulation import open_g1

START = StartKey(CampaignId(7))


def first() -> GrainSale:
    state = open_g1(START)
    scene = state.campaign
    return GrainSale(
        Position(state.time.opening, 1), 1, "Бор",
        scene.farmers.household, scene.townspeople.household,
        scene.treasury, scene.farmers.account, PricePerMeasure(3),
    )


def test_unsold_and_protected() -> None:
    state = open_g1(START)
    sale = first()
    market = state.market.sell(sale, state.stocks)
    stocks = state.stocks.deliver(sale)
    assert stocks.free == market.remaining == Measures(3)
    assert stocks.ration == Measures(1)
    assert stocks.deliveries == market.sales == (sale,)
    assert market.offered == Measures(4)
    with pytest.raises(ValueError):
        market.close(state.stocks)
    with pytest.raises(ValueError):
        replace(market, offered=Measures(5)).check_offer(stocks)
    closed = market.close(stocks)
    assert closed.remaining == Measures(3)
    with pytest.raises(ValueError):
        closed.sell(replace(sale, number=2), stocks)
    with pytest.raises(ValueError):
        closed.close(stocks)
    assert state == open_g1(START)


def test_four_transfers() -> None:
    state = open_g1(START)
    market, stocks = state.market, state.stocks
    for n in range(1, 5):
        sale = replace(first(), number=n)
        market = market.sell(sale, stocks)
        stocks = stocks.deliver(sale)
        assert market.remaining == stocks.free == Measures(4 - n)
        assert stocks.ration == Measures(n)
        with pytest.raises(ValueError):
            market.sell(sale, stocks)
        with pytest.raises(ValueError):
            stocks.deliver(sale)
    fifth = replace(first(), number=5)
    with pytest.raises(ValueError):
        stocks.deliver(fifth)
    with pytest.raises(ValueError):
        market.sell(fifth, stocks)
    assert market.close(stocks).remaining == Measures(0)
    assert stocks.ration == Measures(4)


def test_wrong_grain() -> None:
    state = open_g1(START)
    sale = first()
    market = state.market.sell(sale, state.stocks)
    stocks = state.stocks.deliver(sale)
    second = replace(sale, number=2)
    for wrong in (
        replace(second, recipient=stocks.seller),
        replace(second, seller=stocks.recipient),
        replace(second, source=replace(sale.source, number=2)),
        replace(second, number=3),
    ):
        with pytest.raises(ValueError):
            stocks.deliver(wrong)
        with pytest.raises(ValueError):
            market.sell(wrong, stocks)
    with pytest.raises(ValueError):
        market.sell(replace(second, price=PricePerMeasure(4)), stocks)
    with pytest.raises(ValueError):
        replace(sale, number=0)
    bad: Any
    for bad in (True, 1.0, Coins(1)):
        with pytest.raises(TypeError):
            replace(sale, number=bad)
        with pytest.raises(TypeError):
            replace(sale, price=bad)
    assert state == open_g1(START)
