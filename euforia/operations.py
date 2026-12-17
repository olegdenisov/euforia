"""Согласование операций владельцев внутри приватной подготовки G1."""

from dataclasses import dataclass

from .g1 import (
    AidConditions,
    Campaign,
    Community,
    CrownSummary,
    Decision,
    Finance,
    FoodRecord,
    GrainSale,
    Market,
    Population,
    Position,
    SpendingLimit,
    Stocks,
    first_year,
)
from .quantities import Coins, Measures
from .scheduler import G1Order


@dataclass(frozen=True, slots=True)
class AidResult:
    finance: Finance
    stocks: Stocks
    market: Market
    stop_reason: str


def execute_aid(
    scene: Campaign, decision: Decision, terms: AidConditions, ceiling: SpendingLimit,
    finance: Finance, stocks: Stocks, market: Market, population: Population,
    *, order: G1Order | None = None,
) -> AidResult:
    """F.01 и F.02. Только согласованные стороны доступны следующей выдаче."""
    plan = decision.request
    if (
        terms.source != decision.position or terms.limit != plan.limit
        or terms.province != plan.province or terms.province != scene.province
        or plan.key.opening != decision.position.opening
    ):
        raise ValueError("Помощь не соответствует зарегистрированному решению")
    if (
        finance.treasury.id != scene.treasury or finance.commune.id != scene.farmers.account
        or finance.artel.id != scene.townspeople.account
        or stocks.seller != scene.farmers.household
        or stocks.recipient != scene.townspeople.household
        or population.group != scene.townspeople.group
        or population.need != scene.food_need or stocks.free != scene.free_grain
        or stocks.ration != Measures(0) or stocks.deliveries or stocks.use is not None
        or market.price != scene.price
    ):
        raise ValueError("Стороны или условия помощи расходятся со сценой")

    market.check_offer(stocks)
    funds = finance.reserve(terms, ceiling)
    if (
        funds.reservation != ceiling or funds.reserved != terms.limit
        or funds.treasury != finance.treasury or funds.commune != finance.commune
        or funds.artel != finance.artel or funds.payments or funds.released is not None
    ):
        raise ValueError("Нарушен резерв помощи")

    while True:
        need = population.need - stocks.ration
        request = funds.request(need, market.price)
        if need.value == 0:
            reason = "Нужда покрыта"
            break
        if market.remaining.value == 0:
            reason = "Нет предложения"
            break
        if request.value == 0:
            if funds.reserved.value >= market.price.value:
                raise ValueError("Преждевременная остановка помощи")
            reason = "Лимита не хватает на целую меру"
            break

        sale = market.quote(terms, scene)
        if (
            sale.source != terms.source or sale.province != terms.province
            or sale.payer != scene.treasury or sale.payee != scene.farmers.account
            or sale.seller != scene.farmers.household
            or sale.recipient != scene.townspeople.household
            or sale.price != scene.price or sale.number != len(market.sales) + 1
        ):
            raise ValueError("Подменено основание продажи")
        sold = market.sell(sale, stocks)
        paid = funds.pay(sale)
        delivered = stocks.deliver(sale)

        _check_sale(sale, market, sold, funds, paid, stocks, delivered)
        market, funds, stocks = sold, paid, delivered

    if order is not None:
        order.enter("F.02")
    released = funds.release()
    closed = market.close(stocks)
    if (
        released.released != funds.reserved or released.reserved != Coins(0)
        or released.reservation != ceiling or released.payments != funds.payments
        or released.treasury != funds.treasury or released.commune != funds.commune
        or released.artel != funds.artel or not closed.closed
        or closed.sales != market.sales or closed.remaining != stocks.free
        or closed.price != market.price or closed.seller != market.seller
    ):
        raise ValueError("Нарушено закрытие помощи")
    return AidResult(released, stocks, closed, reason)


def _check_sale(
    sale: GrainSale, market: Market, sold: Market, funds: Finance, paid: Finance,
    stocks: Stocks, delivered: Stocks,
) -> None:
    # I07, I14, I17. Общего баланса недостаточно при подмене одной стороны.
    if (
        sold.sales != (*market.sales, sale) or sold.closed
        or sold.offered != market.offered or sold.price != market.price
        or sold.seller != market.seller
        or paid.payments != sold.sales or delivered.deliveries != sold.sales
        or paid.reservation != funds.reservation or paid.released is not None
        or paid.treasury.id != sale.payer or paid.commune.id != sale.payee
        or paid.artel != funds.artel
        or funds.treasury.balance - paid.treasury.balance != sale.cost
        or paid.commune.balance - funds.commune.balance != sale.cost
        or funds.reserved - paid.reserved != sale.cost
        or delivered.seller != sale.seller or delivered.recipient != sale.recipient
        or stocks.free - delivered.free != Measures(1)
        or delivered.ration - stocks.ration != Measures(1)
        or delivered.free != sold.remaining or delivered.use is not None
    ):
        raise ValueError("Стороны продажи не согласованы")


def consume_food(
    source: Position, year: int, people: Community, population: Population,
    before: CrownSummary, aid: AidResult,
) -> tuple[Stocks, FoodRecord]:
    """G.03. З списывает, Н измеряет, И сохраняет обе даты и основания."""
    stocks = aid.stocks
    if (
        not aid.market.closed or aid.finance.released is None
        or aid.finance.reservation is None or aid.finance.reservation.source != source
        or stocks.deliveries != aid.market.sales or stocks.deliveries != aid.finance.payments
        or population.group != people.group or before.initial_need != population.need
    ):
        raise ValueError("Нет согласованного результата помощи для потребления")

    after = stocks.consume(source, year, people)
    use = after.use
    if (
        use is None or use.household != people.household or not first_year(year, use.year)
        or after.recipient != stocks.recipient or after.seller != stocks.seller
        or after.free != stocks.free or after.deliveries != stocks.deliveries
        or after.ration != Measures(0) or use.quantity != stocks.ration
    ):
        raise ValueError("Нет подтверждения однократного списания")
    fact = population.measure(source, year, use)
    if (
        fact.source != source or not first_year(fact.year) or fact.group != population.group
        or fact.consumed != use.quantity or fact.consumed + fact.deficit != population.need
    ):
        raise ValueError("Измерение расходится с потреблением")
    record = before.record(stocks.ration, aid.finance.spent, fact)
    if (
        record.before != before or record.fact != fact or not record.dated()
        or record.delivered != stocks.ration or record.spent != aid.finance.spent
    ):
        raise ValueError("Искажены сведения о помощи")
    return after, record
