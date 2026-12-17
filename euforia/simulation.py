"""Подготовка границы A локального профиля VS1."""

from copy import deepcopy
from dataclasses import dataclass

from .g1 import (
    Account,
    AidConditions,
    AidPlan,
    Campaign,
    Crown,
    CrownSummary,
    Finance,
    FoodRecord,
    Government,
    Market,
    Population,
    SpendingLimit,
    Stocks,
    Timekeeping,
)
from .identity import StartKey
from .operations import AidResult, consume_food, execute_aid
from .quantities import Coins, Measures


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


def admit(state: State, actor: Crown, plan: AidPlan) -> AidPlan:
    """Проверка B.01 без регистрации. Повторяется для окончательного плана."""
    if type(plan) is not AidPlan:
        raise TypeError("Нужен полный план помощи")
    state.government.require_right(actor, plan.author)
    state.government.require_plan(state.time.opening, state.campaign.province, plan)
    checked = state.finance.check_budget(plan.limit)
    return state.government.approve(plan, checked)


@dataclass(frozen=True, slots=True)
class _Candidate:
    """Только изменения Вр, В и Д поверх неизменного A. Не граница публикации."""

    base: State
    time: Timekeeping
    conditions: AidConditions
    ceiling: SpendingLimit


def _prepare(state: State, actor: Crown, plan: AidPlan) -> _Candidate:
    # B.01. Принимается исходное решение целиком, до появления условий.
    approved = admit(state, actor, plan)
    time = state.time.register(approved)
    if time.cursor != state.time.cursor + 1:
        raise ValueError("Требуется ровно одна регистрация решения")
    decision = time.decisions[-1]
    if (
        decision.position.number != time.cursor
        or decision.position.opening != state.time.opening
        or decision.request != plan
    ):
        raise ValueError("Нарушена регистрация исходного решения")

    # B.04 следует непосредственно за B.01 в VS1.
    terms = state.government.bind(decision)
    if (
        terms.source != decision.position
        or terms.province != plan.province
        or terms.limit != plan.limit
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


def _prepare_aid(state: State, actor: Crown, plan: AidPlan) -> _AidCandidate:
    accepted = _prepare(state, actor, plan)
    aid = execute_aid(
        state.campaign, accepted.time.decisions[-1], accepted.conditions,
        accepted.ceiling, state.finance, state.stocks, state.market, state.population,
    )
    return _AidCandidate(accepted, aid)


@dataclass(frozen=True, slots=True)
class _FoodCandidate:
    accepted: _Candidate
    aid: AidResult
    stocks: Stocks
    information: FoodRecord


def _prepare_food(state: State, actor: Crown, plan: AidPlan) -> _FoodCandidate:
    candidate = _prepare_aid(state, actor, plan)
    accepted = candidate.accepted
    stocks, information = consume_food(
        accepted.conditions.source, accepted.time.year, state.campaign.townspeople,
        state.population, state.information, candidate.aid,
    )
    return _FoodCandidate(accepted, candidate.aid, stocks, information)
