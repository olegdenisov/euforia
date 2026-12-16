from dataclasses import FrozenInstanceError
from operator import add, mul, sub
from typing import Any

import pytest

from euforia.quantities import Coins, Measures, PricePerMeasure


def test_cost() -> None:
    assert Measures(4) * PricePerMeasure(3) == Coins(12)
    assert Measures(0) * PricePerMeasure(3) == Coins(0)
    assert Measures(2**100 + 1) * PricePerMeasure(3) == Coins(2**101 + 2**100 + 3)


def test_units() -> None:
    grain, cash = Measures(1), Coins(1)
    assert len({grain, cash, PricePerMeasure(1), 1}) == 4
    for left, right in ((grain, cash), (cash, grain), (cash, 1)):
        for operation in (add, sub, mul):
            with pytest.raises(TypeError):
                operation(left, right)
    with pytest.raises(TypeError):
        mul(grain, 3)
    assert (grain, cash) == (Measures(1), Coins(1))


@pytest.mark.parametrize("unit", [Coins, Measures], ids=["coins", "measures"])
def test_balance(unit: type[Coins] | type[Measures]) -> None:
    one = unit(1)
    assert sub(one, one) == unit(0)
    with pytest.raises(ValueError):
        sub(one, unit(2))
    with pytest.raises(FrozenInstanceError):
        setattr(one, "value", 0)
    assert one.value == 1


@pytest.mark.parametrize("bad", [True, 1.0, "1"], ids=["bool", "float", "text"])
def test_non_integer(bad: Any) -> None:
    for kind in (Coins, Measures, PricePerMeasure):
        with pytest.raises(TypeError):
            kind(bad)


def test_negative() -> None:
    for kind in (Coins, Measures, PricePerMeasure):
        with pytest.raises(ValueError):
            kind(-1)
    with pytest.raises(ValueError):
        PricePerMeasure(0)
