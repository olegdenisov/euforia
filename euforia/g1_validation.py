"""Сверка уже закрытого G1 теми же проверками, что и при подготовке."""

from .g1 import Account, CrownSummary, Finance, Market, Population, Stocks, Timekeeping
from .operations import AidResult
from .quantities import Coins, Measures
from .simulation import (
    State,
    _Candidate,
    _check_finance,
    _check_flows,
    _check_start,
    _FoodCandidate,
    _YearCandidate,
)


def check_history(start: State, end: _YearCandidate | None) -> None:
    _check_start(start)
    scene = start.campaign
    first, second = scene.farmers, scene.townspeople
    a, b = first.household, second.household
    population = Population(second.group, scene.food_need)
    if (
        start.government.spending_allowed is not True
        or start.finance != Finance(Account(scene.treasury, scene.initial_cash),
                                    Account(first.account, Coins(0)), Account(second.account, Coins(0)))
        or start.stocks != Stocks(a, scene.free_grain, b, Measures(0))
        or start.market != Market(a, scene.free_grain, scene.price)
        or start.population != population
        or start.information.report is not None
    ):
        raise ValueError("Исходные значения G1")
    if end is None:
        return

    state = end.state
    report = state.information.report
    decision, = state.time.decisions
    plan = decision.request
    funds = state.finance
    reserve = funds.reservation
    if (
        report is None or reserve is None or state.campaign != scene
        or state.government != start.government or state.population != population
        or state.stocks.use is None or not state.information.dated()
        or state.information != CrownSummary(
            state.time.opening, state.time.year, scene.crown, scene.province,
            funds.treasury.balance, scene.price, scene.food_need, report)
        or report.seller != first.group or report.limit != plan.limit
        or report.treasury != funds.treasury.balance
        or end.continuation.fact != report.food.fact
        or end.continuation.treasury != report.treasury
    ):
        raise ValueError("Отчёт, решение или доставка")
    _check_finance(state.time, scene, funds)
    # Представление сохранённых свидетельств на момент годовой сверки.
    # Здесь нет регистрации, выдачи, потребления или подготовки открытия.
    source = Timekeeping(start.time.opening, decisions=(decision,))
    accepted = _Candidate(start, source, end.conditions, reserve)
    aid = AidResult(funds, state.stocks, state.market, report.stop_reason)
    _check_flows(start, _FoodCandidate(accepted, aid, state.stocks, report.food), plan)
