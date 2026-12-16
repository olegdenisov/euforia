"""Целые остатки и цена зерна в монетах за меру."""

from dataclasses import dataclass
from typing import Self, final


@dataclass(frozen=True, slots=True)
class _Amount:
    value: int

    def __post_init__(self) -> None:
        if type(self.value) is not int:
            raise TypeError("Количество должно быть целым")
        if self.value < 0:
            raise ValueError("Отрицательный остаток")

    def __add__(self, other: Self) -> Self:
        if type(other) is not type(self):
            return NotImplemented
        return type(self)(self.value + other.value)

    def __sub__(self, other: Self) -> Self:
        if type(other) is not type(self):
            return NotImplemented
        return type(self)(self.value - other.value)


@final
class Coins(_Amount):
    __slots__ = ()


@final
@dataclass(frozen=True, slots=True)
class PricePerMeasure:
    value: int

    def __post_init__(self) -> None:
        if type(self.value) is not int:
            raise TypeError("Цена должна быть целой")
        if self.value <= 0:
            raise ValueError("Цена должна быть положительной")


@final
class Measures(_Amount):
    __slots__ = ()

    def __mul__(self, price: PricePerMeasure) -> Coins:
        if type(price) is not PricePerMeasure:
            return NotImplemented
        return Coins(self.value * price.value)
