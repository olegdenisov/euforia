"""Приватная подготовка A1 и перехода A1 → A2 локального профиля VS1."""

from copy import deepcopy
from dataclasses import dataclass

from .g1 import (
    Account,
    AidConditions,
    AidPlan,
    Campaign,
    Continuation,
    Crown,
    CrownSummary,
    Decision,
    Finance,
    FoodRecord,
    Government,
    Market,
    Population,
    Position,
    SpendingLimit,
    Stocks,
    Timekeeping,
    YearReport,
    first_year,
)
from .identity import Opening, PlanKey, StartKey, Version
from .operations import AidResult, consume_food, execute_aid
from .quantities import Coins, Measures
from .scheduler import G1Order


@dataclass(frozen=True, slots=True)
class State:
    campaign: Campaign
    time: Timekeeping
    government: Government
    finance: Finance
    stocks: Stocks
    market: Market
    population: Population
    information: CrownSummary

    def summary(self) -> CrownSummary:
        return deepcopy(self.information)


def open_g1(start: StartKey) -> State:
    scene = Campaign.g1(start)
    government = Government(scene.crown, spending_allowed=True)
    finance = Finance(
        Account(scene.treasury, scene.initial_cash),
        Account(scene.farmers.account, Coins(0)),
        Account(scene.townspeople.account, Coins(0)),
    )
    stocks = Stocks(
        scene.farmers.household, scene.free_grain,
        scene.townspeople.household, Measures(0),
    )
    market = Market(stocks.seller, stocks.free, scene.price)

    # A.01. Условие G1 заменяет расчёты до помощи.
    time = Timekeeping.begin(start)
    population = Population(scene.townspeople.group, scene.food_need)

    # A.04. Сведения короны не зависят от касс и запасов хозяйств.
    information = CrownSummary(
        time.opening, time.year, government.crown, scene.province,
        finance.treasury.balance, market.price, scene.food_need,
    )
    return State(scene, time, government, finance, stocks, market, population, information)


def _check_finance(time: Timekeeping, scene: Campaign, funds: Finance) -> None:
    """B.01. Сначала основание Д на текущем открытии G1, затем остаток казны."""
    root = StartKey(scene.treasury.origin.campaign).root
    first = Opening(root, b"VS1/G1/1/A1")
    if time.at_year(1) and time.opening == first:
        if funds.reservation is not None or funds.payments or funds.released is not None:
            raise ValueError("Чужое основание Д для A1")
        expected = scene.initial_cash
    else:
        if (
            not time.at_year(2) or time.cursor != 1
            or time.opening != Opening(Version(root.branch, 1), b"VS1/G1/1/A2")
        ):
            raise ValueError("Нет основания Д для этого открытия")
        decision = time.decisions[-1]
        source, request = decision.position, decision.request
        limit = request.limit
        if (
            source != Position(first, 1) or request.key != PlanKey(first)
            or request.author != scene.crown or request.province != scene.province
            or type(limit) is not Coins or limit.value > scene.initial_cash.value
            or funds.reservation != SpendingLimit(source, limit)
        ):
            raise ValueError("Чужое основание Д для A2")

        # В G1 нужда и предложение покрывают весь доступный казне объём.
        quantity = Measures(limit.value // scene.price.value)
        spent = quantity * scene.price
        if len(funds.payments) != quantity.value or funds.released != limit - spent:
            raise ValueError("Неверное закрытие резерва Д")
        for number, sale in enumerate(funds.payments, 1):
            if (
                sale.source != source or sale.number != number or sale.province != request.province
                or sale.payer != scene.treasury or sale.payee != scene.farmers.account
                or sale.seller != scene.farmers.household or sale.recipient != scene.townspeople.household
                or sale.price != scene.price or sale.cost != Measures(1) * scene.price
            ):
                raise ValueError("Чужой платёж Д")
        expected = scene.initial_cash - spent

    treasury = funds.treasury
    if treasury.id != scene.treasury:
        raise ValueError("Казна другой кампании")
    if treasury.balance != expected:
        raise ValueError("Остаток казны расходится с движениями Д")


def admit(state: State, actor: Crown, plan: AidPlan, *, require_start: bool = False) -> AidPlan:
    """Проверка B.01 без регистрации. Повторяется для окончательного плана."""
    if type(plan) is not AidPlan:
        raise TypeError("Нужен полный план помощи")
    state.government.require_right(actor, plan.author)
    time, scene = state.time, state.campaign
    state.government.require_plan(time.opening, scene.province, plan)
    if require_start and (
        not time.at_year(1) or time.cursor != 0
        or time.opening != Opening(StartKey(scene.treasury.origin.campaign).root, b"VS1/G1/1/A1")
    ):
        raise ValueError("Нарушено открытие A1")
    funds = state.finance
    _check_finance(time, scene, funds)
    checked = funds.check_budget(plan.limit)
    return state.government.approve(plan, checked)


@dataclass(frozen=True, slots=True)
class _Candidate:
    """Только изменения Вр, В и Д поверх неизменного A. Не граница публикации."""

    base: State
    time: Timekeeping
    conditions: AidConditions
    ceiling: SpendingLimit


@dataclass(frozen=True, slots=True)
class _YearStart:
    """Для полного прохода допуск уже выполнен внутри B.01."""

    order: G1Order
    approved: AidPlan


def _prepare(
    state: State, actor: Crown, plan: AidPlan, *, start: _YearStart | None = None,
) -> _Candidate:
    # B.01. Принимается исходное решение целиком, до появления условий.
    approved = admit(state, actor, plan) if start is None else start.approved
    previous = state.time
    time = previous.register(approved)
    if time.cursor != previous.cursor + 1:
        raise ValueError("Требуется ровно одна регистрация решения")
    if time.decisions[:-1] != previous.decisions:
        raise ValueError("Нарушен префикс решений")
    decision = time.decisions[-1]
    if (
        type(time.year) is not int or type(time.closed_years) is not int
        or time.opening != previous.opening or time.year != previous.year
        or time.closed_years != previous.closed_years
        or type(decision.position.number) is not int or decision.position.number != time.cursor
        or decision.position.opening != previous.opening
        or decision.request != plan
    ):
        raise ValueError("Нарушена регистрация исходного решения")

    # B.04 следует непосредственно за B.01 в VS1.
    if start is not None:
        start.order.enter("B.04")
    terms = state.government.bind(decision)
    if (
        terms.source != decision.position
        or terms.province != decision.request.province
        or terms.limit != decision.request.limit
    ):
        raise ValueError("Условия не соответствуют решению")
    ceiling = state.finance.authorize(terms.source, terms.limit)
    if ceiling.source != terms.source or ceiling.amount != terms.limit:
        raise ValueError("Предел не соответствует условиям")
    return _Candidate(state, time, terms, ceiling)


@dataclass(frozen=True, slots=True)
class _AidCandidate:
    accepted: _Candidate
    aid: AidResult


def _prepare_aid(
    state: State, actor: Crown, plan: AidPlan, *, start: _YearStart | None = None,
) -> _AidCandidate:
    accepted = _prepare(state, actor, plan, start=start)
    order = start.order if start is not None else None
    if order is not None:
        order.enter("F.01")
        _check_start(state)
    aid = execute_aid(
        state.campaign, accepted.time.decisions[-1], accepted.conditions,
        accepted.ceiling, state.finance, state.stocks, state.market, state.population,
        order=order,
    )
    return _AidCandidate(accepted, aid)


@dataclass(frozen=True, slots=True)
class _FoodCandidate:
    accepted: _Candidate
    aid: AidResult
    stocks: Stocks
    information: FoodRecord


def _prepare_food(
    state: State, actor: Crown, plan: AidPlan, *, start: _YearStart | None = None,
) -> _FoodCandidate:
    candidate = _prepare_aid(state, actor, plan, start=start)
    accepted = candidate.accepted
    if start is not None:
        start.order.enter("G.03")
    stocks, information = consume_food(
        accepted.conditions.source, accepted.time.year, state.campaign.townspeople,
        state.population, state.information, candidate.aid,
    )
    return _FoodCandidate(accepted, candidate.aid, stocks, information)


def _check_start(state: State) -> None:
    """Сверка основания G1 до первого расхода, без повторного открытия."""
    time, scene = state.time, state.campaign
    start = StartKey(time.opening.version.branch.campaign)
    if (
        not time.at_year(1) or time != Timekeeping(Opening(start.root, b"VS1/G1/1/A1"))
        or state.information.opening != time.opening or state.information.year != time.year
        or type(state.information.year) is not int
        or state.market.closed
        or scene != Campaign.g1(start) or state.government.crown != scene.crown
        or state.finance.treasury.balance != scene.initial_cash
        or state.finance.commune.balance != Coins(0) or state.finance.artel.balance != Coins(0)
        or state.information != CrownSummary(
            time.opening, time.year, scene.crown, scene.province,
            scene.initial_cash, scene.price, scene.food_need,
        )
    ):
        raise ValueError("Нарушена исходная граница A1")


def _check_flows(state: State, food: _FoodCandidate, plan: AidPlan) -> None:
    """Годовая сверка по началу, потокам Р/Д/З, списанию З и измерению Н."""
    accepted, aid, stocks = food.accepted, food.aid, food.stocks
    market, funds = aid.market, aid.finance
    record, fact = food.information, food.information.fact
    source = Position(state.time.opening, state.time.cursor + 1)
    if (
        accepted.base != state
        or accepted.time.opening != state.time.opening or not accepted.time.at_year(1)
        or accepted.time.decisions != (*state.time.decisions, Decision(source, plan))
        or plan.key.opening != source.opening or plan.author != state.government.crown
        or plan.province != state.campaign.province
        or accepted.conditions != AidConditions(source, plan.province, plan.limit)
        or accepted.ceiling != SpendingLimit(source, plan.limit)
        or funds.reservation != accepted.ceiling or market.closed is not True
        or market.sales != funds.payments or market.sales != stocks.deliveries
        or stocks.deliveries != aid.stocks.deliveries or stocks.use is None
        or record.before != state.information or not record.dated() or fact.source != source
    ):
        raise ValueError("Неполный пакет владельцев года")

    quantity = Measures(len(market.sales))
    spent = quantity * state.market.price
    if not fact.deficit.value:
        reason = "Нужда покрыта"
    elif not stocks.free.value:
        reason = "Нет предложения"
    else:
        reason = "Лимита не хватает на целую меру"
    for number, sale in enumerate(market.sales, 1):
        if (
            sale.source != source or sale.number != number or sale.province != plan.province
            or sale.seller != state.stocks.seller or sale.recipient != state.stocks.recipient
            or sale.payer != state.finance.treasury.id or sale.payee != state.finance.commune.id
            or sale.price != state.market.price
        ):
            raise ValueError("Подменена сторона продажи за год")
    if (
        funds.spent != spent or funds.released != plan.limit - spent
        or funds.treasury.id != state.finance.treasury.id
        or funds.commune.id != state.finance.commune.id or funds.artel != state.finance.artel
        or funds.treasury.balance + spent != state.finance.treasury.balance
        or funds.commune.balance != state.finance.commune.balance + spent
        or market.price != state.market.price or market.seller != state.market.seller
        or market.offered != state.market.offered or market.remaining != stocks.free
        or stocks.free + quantity != state.stocks.free or stocks.ration != Measures(0)
        or stocks.seller != state.stocks.seller or stocks.recipient != state.stocks.recipient
        or stocks.use.source != source or not first_year(stocks.use.year)
        or stocks.use.group != state.population.group or stocks.use.household != stocks.recipient
        or stocks.use.quantity != quantity or fact.consumed != quantity
        or fact.group != state.population.group
        or fact.deficit + quantity != state.population.need
        or record.spent != spent or record.delivered != quantity or aid.stop_reason != reason
        or (fact.deficit.value and stocks.free.value and funds.released.value >= market.price.value)
    ):
        raise ValueError("Расхождение годовых потоков")


@dataclass(frozen=True, slots=True)
class _YearCandidate:
    """Весь результат до фиксации. Основание перехода — позиция в условиях В."""

    conditions: AidConditions
    continuation: Continuation
    state: State


def _prepare_year(state: State, actor: Crown, plan: AidPlan) -> _YearCandidate:
    order = G1Order()
    order.enter("B.01")
    approved = admit(state, actor, plan, require_start=True)
    # Отдельная копия только для сверок. Вр остаётся единственным автором истории.
    request = deepcopy(plan)
    food = _prepare_food(state, actor, plan, start=_YearStart(order, approved))
    _check_flows(state, food, request)
    terms, time = food.accepted.conditions, food.accepted.time
    funds, market = food.aid.finance, food.aid.market
    fact = food.information.fact
    treasury = funds.treasury.balance

    order.enter("H.03")
    outcome = state.campaign.continue_g1(time.year, fact, treasury)
    if (
        outcome != Continuation(state.time.year, fact, treasury)
        or not first_year(outcome.year, outcome.fact.year)
    ):
        raise ValueError("Нет подтверждения К для продолжения")

    order.enter("H.04")
    seller = state.campaign.farmers.group
    report = food.information.summarize(terms, outcome, seller, food.aid.stop_reason)
    if (
        report != YearReport(food.information, terms.limit, seller, treasury, food.aid.stop_reason)
        or not report.food.dated()
    ):
        raise ValueError("Неверная сводка года")

    order.enter("A2.01")
    year, opening = time.next_opening(outcome, report)
    old = state.time.opening.version
    if (
        type(year) is not int or year != state.time.year + 1
        or opening != Opening(Version(old.branch, old.number + 1), b"VS1/G1/1/A2")
    ):
        raise ValueError("Неверное открытие A2")

    order.enter("A2.04")
    delivery = report.deliver(year, opening, state.government.crown, market.price)
    if (
        delivery != CrownSummary(
            opening, year, state.government.crown, state.campaign.province,
            treasury, state.market.price, state.information.initial_need, report,
        )
        or not delivery.dated()
    ):
        raise ValueError("Неверная доставка A2")

    order.enter("H.06")
    information = report.finish(delivery)
    if information != delivery or not information.dated():
        raise ValueError("И не подтвердил доставку")
    closed = time.close_year(opening, information)
    if (
        type(closed) is not Timekeeping or not closed.at_year(2)
        or closed != Timekeeping(opening, year, state.time.closed_years + 1, time.decisions)
    ):
        raise ValueError("Вр не подтвердил единственное закрытие года")
    result = State(
        state.campaign, closed, state.government, funds, food.stocks, market,
        state.population, information,
    )
    candidate = _YearCandidate(terms, outcome, result)
    # H.06 сверяет именно собранный пакет с подтверждениями всех владельцев.
    boundary = candidate.state
    source = Position(state.time.opening, state.time.cursor + 1)
    if (
        candidate.conditions != terms or candidate.continuation != outcome
        or boundary.campaign != state.campaign or boundary.time != closed
        or boundary.government != state.government or boundary.finance != funds
        or boundary.stocks != food.stocks or boundary.market != market
        or boundary.population != state.population or boundary.information != delivery
        or not boundary.time.at_year(2) or not boundary.information.dated()
        or boundary.stocks.use is None or not first_year(
            boundary.stocks.use.year, candidate.continuation.year, candidate.continuation.fact.year,
        )
        or boundary.time.decisions != (*state.time.decisions, Decision(source, request))
        or candidate.conditions != AidConditions(source, request.province, request.limit)
        or boundary.finance.reservation != SpendingLimit(source, request.limit)
    ):
        raise ValueError("Неполная граница A2")
    order.finish()
    return candidate
