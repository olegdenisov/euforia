"""TIME, BOUND. Граница до выбора в G1 первой редакции."""

import time
from dataclasses import FrozenInstanceError, replace
from typing import Any

import pytest

from euforia.g1 import Account, Crown, CrownSummary
from euforia.identity import (
    AccountId,
    CampaignId,
    GroupId,
    HouseholdId,
    MandateId,
    Reference,
    RulerId,
    StartKey,
)
from euforia.quantities import Coins, Measures, PricePerMeasure
from euforia.simulation import open_g1

START = StartKey(CampaignId(7))


def test_first_opening() -> None:
    wrong: Any = START.root
    with pytest.raises(TypeError):
        open_g1(wrong)
    state = open_g1(START)
    clock = state.time
    assert clock.opening.version == START.root
    assert (clock.year, clock.closed_years, clock.cursor) == (1, 0, 0)
    branch = START.root.branch
    crown = Crown(Reference(RulerId(branch, 1), 1), Reference(MandateId(branch, 1), 1))
    assert state.government.crown == state.campaign.crown == crown
    assert state.government.spending_allowed
    assert state.summary() == CrownSummary(
        clock.opening, 1, crown, "Бор", Coins(12), PricePerMeasure(3), Measures(4)
    )
    other = open_g1(StartKey(CampaignId(8)))
    assert other.time.opening != clock.opening
    assert other.government.crown != crown
    assert other.stocks.seller != state.stocks.seller


def test_g1_owners() -> None:
    state = open_g1(START)
    scene = state.campaign
    branch = START.root.branch
    assert scene.province == "Бор"
    assert scene.farmers.group == GroupId(branch, 1)
    assert scene.townspeople.group == state.population.group == GroupId(branch, 2)
    assert state.population.need == Measures(4)
    assert state.finance.treasury == Account(AccountId(branch, 0), Coins(12))
    assert state.finance.commune == Account(AccountId(branch, 1), Coins(0))
    assert state.finance.artel == Account(AccountId(branch, 2), Coins(0))
    assert state.finance.commune.id == scene.farmers.account
    assert state.finance.artel.id == scene.townspeople.account
    assert scene.farmers.household == state.stocks.seller == HouseholdId(branch, 1)
    assert scene.townspeople.household == state.stocks.recipient == HouseholdId(branch, 2)
    assert state.stocks.ration == Measures(0)
    assert state.market.seller == state.stocks.seller
    assert state.market.offered == state.stocks.free == Measures(4)
    assert state.market.price == PricePerMeasure(3)


def test_read_isolated() -> None:
    state = open_g1(START)
    before = open_g1(START)
    copy = state.summary()
    assert replace(copy, treasury=Coins(0)).treasury == Coins(0)
    with pytest.raises(FrozenInstanceError):
        setattr(copy.treasury, "value", 0)
    # Даже принудительная подмена вложенного поля копии не достигает A.
    object.__setattr__(copy.treasury, "value", 0)
    assert state.summary() == state.summary() == before.information
    assert state == before


def test_calendar_independent(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(time, "time", lambda: 0.0)
    first = open_g1(START)
    monkeypatch.setattr(time, "time", lambda: 2_000_000_000.0)
    assert first.summary() == open_g1(START).summary()
    assert first == open_g1(START)
