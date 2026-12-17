"""CASH. Проверка Д отдельно от подбора товара и выдачи."""

from dataclasses import replace
from typing import Any

import pytest

from euforia.g1 import AidPlan, Finance, GrainSale
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.quantities import Coins, Measures, PricePerMeasure
from euforia.simulation import _prepare, open_g1

START = StartKey(CampaignId(7))


def reserved(limit: int) -> tuple[Finance, GrainSale]:
    state = open_g1(START)
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(limit))
    candidate = _prepare(state, actor, plan)
    funds = state.finance.reserve(candidate.conditions, candidate.ceiling)
    sale = GrainSale(
        candidate.conditions.source, 1, "Бор", state.stocks.seller,
        state.stocks.recipient, funds.treasury.id, funds.commune.id, PricePerMeasure(3),
    )
    return funds, sale


def test_reserve_pay_release() -> None:
    funds, sale = reserved(5)
    assert funds.treasury.balance == Coins(12)
    assert funds.reserved == Coins(5)
    paid = funds.pay(sale)
    assert paid.spent == paid.commune.balance == Coins(3)
    assert paid.commune_available_in_f == paid.artel.balance == Coins(0)
    assert paid.treasury.balance == Coins(9)
    assert paid.reserved == Coins(2)
    closed = paid.release()
    assert closed.released == Coins(2) and closed.reserved == Coins(0)
    assert closed.treasury == paid.treasury and closed.commune == paid.commune
    assert closed.artel == funds.artel and closed.payments == (sale,)
    assert funds == reserved(5)[0]


def test_request_quantity() -> None:
    funds, sale = reserved(12)
    assert funds.request(Measures(2), sale.price) == Measures(2)
    for paid, expected in enumerate((4, 3, 2, 1, 0)):
        assert funds.request(Measures(4 - paid), sale.price) == Measures(expected)
        if paid < 4:
            funds = funds.pay(replace(sale, number=paid + 1))

    funds, sale = reserved(8)
    assert funds.request(Measures(1), sale.price) == Measures(1)
    assert funds.request(Measures(4), sale.price) == Measures(2)
    funds = funds.pay(sale)
    assert funds.request(Measures(4), sale.price) == Measures(1)
    funds = funds.pay(replace(sale, number=2))
    assert funds.request(Measures(4), sale.price) == Measures(0)


def test_payment_boundaries() -> None:
    funds, sale = reserved(0)
    assert funds.release().released == Coins(0)
    with pytest.raises(ValueError):
        funds.pay(sale)
    funds, sale = reserved(12)
    large = 2**100 + 1
    funds = replace(funds, commune=replace(funds.commune, balance=Coins(large)))
    for n in range(1, 5):
        funds = funds.pay(replace(sale, number=n))
        assert funds.commune_available_in_f == Coins(large)
        assert funds.commune.balance == Coins(large + 3*n)
        assert funds.treasury.balance == Coins(12 - 3*n)
        assert funds.artel.balance == Coins(0)
    with pytest.raises(ValueError):
        funds.pay(replace(sale, number=5))
    assert funds.release().released == funds.treasury.balance == Coins(0)


def test_wrong_payment() -> None:
    funds, sale = reserved(5)
    for wrong in (
        replace(sale, price=PricePerMeasure(6)),
        replace(sale, source=replace(sale.source, number=2)),
        replace(sale, number=2),
        replace(sale, payee=funds.artel.id),
        replace(sale, payer=funds.commune.id),
    ):
        with pytest.raises(ValueError):
            funds.pay(wrong)
    paid = funds.pay(sale)
    with pytest.raises(ValueError, match="порядок"):
        paid.pay(sale)
    with pytest.raises(ValueError, match="сверх"):
        paid.pay(replace(sale, number=2))
    for inactive in (open_g1(START).finance, paid.release()):
        with pytest.raises(ValueError):
            inactive.pay(sale)
        with pytest.raises(ValueError):
            inactive.release()
    assert funds == reserved(5)[0]


def test_wrong_reserve() -> None:
    state = open_g1(START)
    actor = state.government.crown
    plan = AidPlan(PlanKey(state.time.opening), actor, "Бор", Coins(5))
    candidate = _prepare(state, actor, plan)
    terms, cap = candidate.conditions, candidate.ceiling
    funds = state.finance
    with pytest.raises(ValueError):
        funds.reserve(terms, replace(cap, amount=Coins(6)))
    with pytest.raises(ValueError):
        funds.reserve(replace(terms, limit=Coins(13)), replace(cap, amount=Coins(13)))
    with pytest.raises(ValueError):
        replace(funds, commune=funds.artel).reserve(terms, cap)
    with pytest.raises(ValueError):
        funds.reserve(terms, cap).release().reserve(terms, cap)
    bad: Any
    for bad in (True, 5, 5.0, Measures(5)):
        with pytest.raises(TypeError):
            funds.check_budget(bad)
    assert state == open_g1(START)
