"""Секции владельцев для локальной сцены Бора без производства и сбора."""

from copy import deepcopy
from dataclasses import dataclass, replace

from .identity import (
    AccountId,
    GroupId,
    HouseholdId,
    MandateId,
    Opening,
    PlanKey,
    Reference,
    RulerId,
    StartKey,
)
from .quantities import Coins, Measures, PricePerMeasure


@dataclass(frozen=True, slots=True)
class Community:
    group: GroupId
    household: HouseholdId
    account: AccountId


@dataclass(frozen=True, slots=True)
class Crown:
    ruler: Reference[RulerId]
    mandate: Reference[MandateId]


@dataclass(frozen=True, slots=True)
class Campaign:
    """К. Условия и определения G1 первой редакции."""

    province: str
    farmers: Community
    townspeople: Community
    treasury: AccountId
    crown: Crown
    initial_cash: Coins
    free_grain: Measures
    food_need: Measures
    price: PricePerMeasure

    @classmethod
    def g1(cls, start: StartKey) -> Campaign:
        if type(start) is not StartKey:
            raise TypeError("Ожидался ключ старта")
        branch = start.root.branch

        def community(number: int) -> Community:
            return Community(
                GroupId(branch, number),
                HouseholdId(branch, number),
                AccountId(branch, number),
            )

        return cls(
            province="Бор",
            farmers=community(1),
            townspeople=community(2),
            treasury=AccountId(branch, 0),
            crown=Crown(Reference(RulerId(branch, 1), 1), Reference(MandateId(branch, 1), 1)),
            initial_cash=Coins(12),
            free_grain=Measures(4),
            food_need=Measures(4),
            price=PricePerMeasure(3),
        )


@dataclass(frozen=True, slots=True)
class AidPlan:
    """Весь выбор VS1. Ключ задаёт единственное окно действия."""

    key: PlanKey
    author: Crown
    province: str
    limit: Coins


@dataclass(frozen=True, slots=True)
class Position:
    opening: Opening
    number: int


@dataclass(frozen=True, slots=True)
class Decision:
    position: Position
    request: AidPlan


@dataclass(frozen=True, slots=True)
class Timekeeping:
    """Вр. Первое открытие сразу готово к выбору."""

    opening: Opening
    year: int = 1
    closed_years: int = 0
    decisions: tuple[Decision, ...] = ()

    @property
    def cursor(self) -> int:
        return len(self.decisions)

    @classmethod
    def begin(cls, start: StartKey) -> Timekeeping:
        return cls(Opening(start.root, b"VS1/G1/1/A1"))

    def register(self, plan: AidPlan) -> Timekeeping:
        """Вр. B.01 только в кандидате, одна позиция на открытие."""
        plan.key.require_for(self.opening.version, self.opening)
        if self.decisions and self.decisions[-1].position.opening == self.opening:
            raise ValueError("Решение для этого открытия уже зарегистрировано")
        position = Position(self.opening, self.cursor + 1)
        decision = Decision(position, deepcopy(plan))
        return replace(self, decisions=(*self.decisions, decision))


@dataclass(frozen=True, slots=True)
class AidConditions:
    """В. Разрешённые условия B.04 со ссылкой на исходный вход."""

    source: Position
    province: str
    limit: Coins


@dataclass(frozen=True, slots=True)
class Government:
    """В. Право расхода действующей короны в данном окне."""

    crown: Crown
    spending_allowed: bool

    def require_right(self, actor: Crown, author: Crown) -> None:
        if (
            type(actor) is not Crown
            or type(author) is not Crown
            or actor != self.crown
            or author != self.crown
            or not self.spending_allowed
        ):
            raise PermissionError("Нет права распорядиться казной")

    def require_plan(self, opening: Opening, province: str, plan: AidPlan) -> None:
        if type(plan.key) is not PlanKey:
            raise TypeError("Нет ключа плана")
        plan.key.require_for(opening.version, opening)
        if type(plan.province) is not str or plan.province != province:
            raise ValueError("Неверный адрес помощи")
        if type(plan.limit) is not Coins:
            raise TypeError("Лимит задаётся в монетах")

    def approve(self, plan: AidPlan, checked: Coins) -> AidPlan:
        """В завершает допуск целого только после подтверждения суммы Д."""
        if checked != plan.limit:
            raise ValueError("Подтверждена другая сумма")
        return plan

    def bind(self, decision: Decision) -> AidConditions:
        plan = decision.request
        return AidConditions(decision.position, plan.province, plan.limit)


@dataclass(frozen=True, slots=True)
class SpendingLimit:
    """Д. Предел по основанию B.04 без расхода казны."""

    source: Position
    amount: Coins


@dataclass(frozen=True, slots=True)
class Account:
    id: AccountId
    balance: Coins


@dataclass(frozen=True, slots=True)
class Finance:
    """Д. Казна и две местные кассы."""

    treasury: Account
    commune: Account
    artel: Account

    def check_budget(self, limit: Coins) -> Coins:
        if limit.value > self.treasury.balance.value:
            raise ValueError("Лимит превышает начальную казну")
        return limit

    def authorize(self, source: Position, limit: Coins) -> SpendingLimit:
        return SpendingLimit(source, limit)


@dataclass(frozen=True, slots=True)
class Stocks:
    """З. Свободное зерно общины и паёк артели в Бору."""

    seller: HouseholdId
    free: Measures
    recipient: HouseholdId
    ration: Measures


@dataclass(frozen=True, slots=True)
class Market:
    """Р. Местное предложение из свободного наличия З."""

    seller: HouseholdId
    offered: Measures
    price: PricePerMeasure


@dataclass(frozen=True, slots=True)
class Population:
    """Н. Непокрытая нужда посадских."""

    group: GroupId
    need: Measures


@dataclass(frozen=True, slots=True)
class CrownSummary:
    """И. Доставка A.04. Нужда задана при старте, без измерения E или G."""

    opening: Opening
    year: int
    crown: Crown
    province: str
    treasury: Coins
    price: PricePerMeasure
    initial_need: Measures
