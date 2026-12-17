"""Секции владельцев для локальной сцены Бора без производства и сбора."""

from copy import deepcopy
from dataclasses import dataclass, field, replace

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
    Version,
)
from .quantities import Coins, Measures, PricePerMeasure


def first_year(*dates: int) -> bool:
    """В VS1 все факты закрываемого года относятся к первому открытию."""
    return all(type(date) is int and date == 1 for date in dates)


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

    def continue_g1(self, year: int, fact: FoodFact, treasury: Coins) -> Continuation:
        """К, H.03. В G1 после первого года выбор остаётся и при пустой казне."""
        if not first_year(year, fact.year) or fact.group != self.townspeople.group:
            raise ValueError("Нет основания для продолжения G1")
        return Continuation(year, fact, treasury)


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

    def __post_init__(self) -> None:
        if type(self.number) is not int or self.number < 1:
            raise ValueError("Нужен целый номер позиции от единицы")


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

    def at_year(self, year: int) -> bool:
        return (
            type(self.year) is int and self.year == year
            and type(self.closed_years) is int and self.closed_years == year - 1
        )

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

    def next_opening(self, outcome: Continuation, report: YearReport) -> tuple[int, Opening]:
        """Вр, A.01. Открытие только по разрешённому продолжению H.04."""
        if (
            not self.at_year(1) or not first_year(outcome.year, outcome.fact.year)
            or not self.decisions or self.decisions[-1].position != outcome.fact.source
            or self.opening != outcome.fact.source.opening
            or report.food.fact != outcome.fact or report.treasury != outcome.treasury
        ):
            raise ValueError("Нет согласованного продолжения для открытия")
        version = self.opening.version
        opening = Opening(Version(version.branch, version.number + 1), b"VS1/G1/1/A2")
        return self.year + 1, opening

    def close_year(self, opening: Opening, delivered: CrownSummary) -> Timekeeping:
        """Вр, H.06. Завершить переход после доставки следующего A."""
        if (
            not self.at_year(1) or not self.decisions
            or delivered.opening != opening or type(delivered.year) is not int
            or delivered.year != self.year + 1
            or delivered.report is None
            or delivered.report.food.fact.source != self.decisions[-1].position
        ):
            raise ValueError("Нельзя закрыть год")
        return Timekeeping(opening, self.year + 1, self.closed_years + 1, self.decisions)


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
class GrainSale:
    """Р. Одна мера в паёк по решению о местной помощи."""

    source: Position
    number: int
    province: str
    seller: HouseholdId
    recipient: HouseholdId
    payer: AccountId
    payee: AccountId
    price: PricePerMeasure
    cost: Coins = field(init=False)

    def __post_init__(self) -> None:
        if type(self.number) is not int or type(self.price) is not PricePerMeasure:
            raise TypeError("Нужны целый номер выдачи и цена за меру")
        if self.number < 1:
            raise ValueError("Нумерация выдач начинается с единицы")
        object.__setattr__(self, "cost", Measures(1) * self.price)


@dataclass(frozen=True, slots=True)
class Finance:
    """Д. Казна и две местные кассы."""

    treasury: Account
    commune: Account
    artel: Account
    reservation: SpendingLimit | None = None
    payments: tuple[GrainSale, ...] = ()
    released: Coins | None = None

    def check_budget(self, limit: Coins) -> Coins:
        if type(limit) is not Coins:
            raise TypeError("Лимит задаётся в монетах")
        if limit.value > self.treasury.balance.value:
            raise ValueError("Лимит превышает начальную казну")
        return limit

    def authorize(self, source: Position, limit: Coins) -> SpendingLimit:
        return SpendingLimit(source, limit)

    def reserve(self, terms: AidConditions, ceiling: SpendingLimit) -> Finance:
        """F.01. Весь предел внутри казны, единственный плательщик — казна."""
        if self.reservation is not None or self.payments or self.released is not None:
            raise ValueError("Повторное резервирование помощи")
        if ceiling.source != terms.source or ceiling.amount != terms.limit:
            raise ValueError("Резерв расходится с решением")
        self.check_budget(ceiling.amount)
        if len({self.treasury.id, self.commune.id, self.artel.id}) != 3:
            raise ValueError("Совпали счета участников")
        return replace(self, reservation=ceiling)

    @property
    def spent(self) -> Coins:
        return Coins(sum(sale.cost.value for sale in self.payments))

    @property
    def reserved(self) -> Coins:
        if self.reservation is None or self.released is not None:
            return Coins(0)
        return self.reservation.amount - self.spent

    @property
    def commune_available_in_f(self) -> Coins:
        return self.commune.balance - self.spent

    def request(self, need: Measures, price: PricePerMeasure) -> Measures:
        """Д. Непокрытая еда в пределах оставшегося резерва."""
        return Measures(min(need.value, self.reserved.value // price.value))

    def pay(self, sale: GrainSale) -> Finance:
        if self.reservation is None or self.released is not None:
            raise ValueError("Нет открытого резерва")
        if sale.source != self.reservation.source or sale.number != len(self.payments) + 1:
            raise ValueError("Чужое основание или нарушен порядок платежей")
        if sale.payer != self.treasury.id or sale.payee != self.commune.id:
            raise ValueError("Платить можно только из казны общине")
        cost = sale.cost
        if cost.value > self.reserved.value:
            raise ValueError("Платёж сверх остатка лимита")
        return replace(
            self,
            treasury=Account(self.treasury.id, self.treasury.balance - cost),
            commune=Account(self.commune.id, self.commune.balance + cost),
            payments=(*self.payments, sale),
        )

    def release(self) -> Finance:
        """F.02. Деньги оставались в казне, обратного перевода нет."""
        if self.reservation is None or self.released is not None:
            raise ValueError("Нет открытого резерва")
        return replace(self, released=self.reserved)


@dataclass(frozen=True, slots=True)
class RationUse:
    """З. Одно списание пайка на питание посадских, включая нулевое."""

    source: Position
    year: int
    group: GroupId
    household: HouseholdId
    quantity: Measures


@dataclass(frozen=True, slots=True)
class Stocks:
    """З. Свободное зерно общины и паёк артели в Бору."""

    seller: HouseholdId
    free: Measures
    recipient: HouseholdId
    ration: Measures
    deliveries: tuple[GrainSale, ...] = ()
    use: RationUse | None = None

    def deliver(self, sale: GrainSale) -> Stocks:
        """З. Только свободная мера, сразу в защищённый паёк."""
        if self.use is not None:
            raise ValueError("Паёк уже списан")
        if (
            sale.seller != self.seller or sale.recipient != self.recipient
            or self.seller == self.recipient
        ):
            raise ValueError("Неверные стороны выдачи")
        if sale.number != len(self.deliveries) + 1:
            raise ValueError("Нарушена очередь выдач")
        if self.deliveries and sale.source != self.deliveries[0].source:
            raise ValueError("Сменилось основание выдачи")
        return replace(
            self, free=self.free - Measures(1), ration=self.ration + Measures(1),
            deliveries=(*self.deliveries, sale),
        )

    def consume(self, source: Position, year: int, people: Community) -> Stocks:
        if self.use is not None:
            raise ValueError("Повторное списание пайка")
        if (
            self.recipient != people.household or self.ration != Measures(len(self.deliveries))
            or any(s.source != source or s.recipient != self.recipient for s in self.deliveries)
        ):
            raise ValueError("Паёк не соответствует доставке")
        use = RationUse(source, year, people.group, self.recipient, self.ration)
        return replace(self, ration=self.ration - use.quantity, use=use)


@dataclass(frozen=True, slots=True)
class Market:
    """Р. Местное предложение из свободного наличия З."""

    seller: HouseholdId
    offered: Measures
    price: PricePerMeasure
    sales: tuple[GrainSale, ...] = ()
    closed: bool = False

    @property
    def remaining(self) -> Measures:
        """После F.02 это непроданное, доступность продажи прекращается."""
        return self.offered - Measures(len(self.sales))

    def check_offer(self, stocks: Stocks) -> None:
        if self.closed:
            raise ValueError("Предложение уже закрыто")
        if (
            self.seller != stocks.seller or self.seller == stocks.recipient
            or self.remaining != stocks.free or self.sales != stocks.deliveries
        ):
            raise ValueError("Предложение не соответствует свободному зерну")

    def quote(self, terms: AidConditions, scene: Campaign) -> GrainSale:
        """Р. Основание следующей меры у единственного продавца G1."""
        return GrainSale(
            terms.source, len(self.sales) + 1, terms.province, self.seller,
            scene.townspeople.household, scene.treasury, scene.farmers.account, self.price,
        )

    def sell(self, sale: GrainSale, stocks: Stocks) -> Market:
        self.check_offer(stocks)
        if (
            self.remaining.value == 0 or sale.seller != self.seller
            or sale.recipient != stocks.recipient or sale.price != self.price
            or sale.number != len(self.sales) + 1
            or (self.sales and sale.source != self.sales[0].source)
        ):
            raise ValueError("Нет такой продажи")
        return replace(self, sales=(*self.sales, sale))

    def close(self, stocks: Stocks) -> Market:
        self.check_offer(stocks)
        return replace(self, closed=True)


@dataclass(frozen=True, slots=True)
class FoodFact:
    """Н. Измерение G.03 по фактическому расходу З."""

    source: Position
    year: int
    group: GroupId
    consumed: Measures
    deficit: Measures


@dataclass(frozen=True, slots=True)
class Population:
    """Н. Непокрытая нужда посадских."""

    group: GroupId
    need: Measures

    def measure(self, source: Position, year: int, use: RationUse) -> FoodFact:
        if use.group != self.group or use.source != source or not first_year(year, use.year):
            raise ValueError("Чужое основание потребления")
        return FoodFact(source, year, self.group, use.quantity, self.need - use.quantity)


@dataclass(frozen=True, slots=True)
class CrownSummary:
    """И. Доставка A.04. Исходная нужда G1 отделена от итога прошлого года."""

    opening: Opening
    year: int
    crown: Crown
    province: str
    treasury: Coins
    price: PricePerMeasure
    initial_need: Measures
    report: YearReport | None = None

    def dated(self) -> bool:
        """На A2 доставка новая, оба основания сводки относятся к A1."""
        return (
            type(self.year) is int and self.year == 2
            and self.report is not None and self.report.food.dated()
        )

    @property
    def affordable(self) -> Measures:
        """Предел по деньгам при наличии предложения и нужды."""
        return Measures(self.treasury.value // self.price.value)

    def record(self, delivered: Measures, spent: Coins, fact: FoodFact) -> FoodRecord:
        """И. Сохранить условие A.04 и отдельный факт G.03 внутри кандидата."""
        if self.opening != fact.source.opening or not first_year(self.year, fact.year):
            raise ValueError("Чужое открытие или год измерения")
        return FoodRecord(self, delivered, spent, fact)


@dataclass(frozen=True, slots=True)
class FoodRecord:
    before: CrownSummary
    delivered: Measures
    spent: Coins
    fact: FoodFact

    def dated(self) -> bool:
        return first_year(self.before.year, self.fact.year)

    def summarize(
        self, terms: AidConditions, outcome: Continuation, seller: GroupId, reason: str,
    ) -> YearReport:
        """И, H.04. Только завершённые факты года и условие до помощи."""
        if terms.source != self.fact.source or self.fact != outcome.fact or not reason:
            raise ValueError("Не согласованы основания сводки")
        return YearReport(self, terms.limit, seller, outcome.treasury, reason)


@dataclass(frozen=True, slots=True)
class Continuation:
    """К. Основание продолжения локальной сцены."""

    year: int
    fact: FoodFact
    treasury: Coins


@dataclass(frozen=True, slots=True)
class YearReport:
    food: FoodRecord
    limit: Coins
    seller: GroupId
    treasury: Coins
    stop_reason: str

    def deliver(
        self, year: int, opening: Opening, crown: Crown, price: PricePerMeasure,
    ) -> CrownSummary:
        """И, A.04. В VS1 цена постоянна, исходная нужда задана К."""
        before = self.food.before
        return CrownSummary(
            opening, year, crown, before.province,
            self.treasury, price, before.initial_need, self,
        )

    def finish(self, delivery: CrownSummary) -> CrownSummary:
        """И, H.06. Сверить доставку с датированными основаниями."""
        before = self.food.before
        if (
            delivery.report != self or delivery.treasury != self.treasury
            or delivery.crown != before.crown or delivery.province != before.province
            or delivery.price != before.price or delivery.initial_need != before.initial_need
            or type(delivery.year) is not int or not self.food.dated()
            or delivery.year != before.year + 1 or delivery.opening == before.opening
        ):
            raise ValueError("Нарушена доставка следующего открытия")
        return delivery
