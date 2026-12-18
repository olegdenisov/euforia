"""Предметные значения двух границ G1. Без SQL и вызовов перехода."""

from dataclasses import fields, is_dataclass

from .canonical import decimal, encode, integer, require
from .g1 import (
    Account,
    AidConditions,
    AidPlan,
    Campaign,
    Continuation,
    CrownSummary,
    Decision,
    Finance,
    FoodFact,
    FoodRecord,
    Government,
    GrainSale,
    Market,
    Population,
    Position,
    RationUse,
    SpendingLimit,
    Stocks,
    Timekeeping,
    YearReport,
)
from .g1_validation import check_history
from .identity import CampaignId, Opening, PlanKey, StartKey, Version
from .layout import Document, Parts, conditions, envelope, read, shape
from .quantities import Coins, Measures, PricePerMeasure
from .simulation import State, _YearCandidate

_REASONS = {"met": "Нужда покрыта", "short": "Лимита не хватает на целую меру"}


def _coins(x: Coins) -> str:
    require(type(x) is Coins, "Нужны монеты")
    return decimal(x.value)


def _grain(x: Measures) -> str:
    require(type(x) is Measures, "Нужны меры")
    return decimal(x.value)


def _price(x: PricePerMeasure) -> str:
    require(type(x) is PricePerMeasure, "Нужна цена")
    return decimal(x.value)


def _sections(u: Document, s: State, j: int) -> Parts:
    funds, stock, market, info = s.finance, s.stocks, s.market, s.information
    p = shape(u, j, len(market.sales))
    p["cash"][0][1:6:2] = [_coins(a.balance) for a in (funds.treasury, funds.commune, funds.artel)]
    p["stock"][0][1:4:2] = [_grain(stock.free), _grain(stock.ration)]
    p["government"][0][1] = s.government.spending_allowed
    p["market"][0][1:4] = [_grain(market.offered), _price(market.price), market.closed]
    p["people"][0][1] = _grain(s.population.need)
    p["delivery"][0][5:8] = [_coins(info.treasury), _price(info.price), _grain(info.initial_need)]
    return p


def _second(u: Document, start: State, end: _YearCandidate) -> Parts:
    s = end.state
    p = _sections(u, s, 1)
    report, use = s.information.report, s.stocks.use
    reserve, released = s.finance.reservation, s.finance.released
    if report is None or use is None or reserve is None or released is None:
        raise ValueError("Нет свидетельств A2")
    decision, = s.time.decisions
    p["input"][0][1][4] = _coins(decision.request.limit)
    bind, reservation, *sales, close, debit, food, outcome, summary, _ = p["facts"]
    bind[5] = _coins(end.conditions.limit)
    reservation[4] = _coins(reserve.amount)
    free, ration = start.stocks.free, start.stocks.ration
    cash, income = start.finance.treasury.balance, start.finance.commune.balance
    for row, sale in zip(sales, s.market.sales, strict=True):
        row[11:] = [_price(sale.price), _coins(sale.cost), _grain(free), _grain(ration),
                    _coins(cash), _coins(income)]
        free, ration = free - Measures(1), ration + Measures(1)
        cash, income = cash - sale.cost, income + sale.cost
    reason, = (key for key, text in _REASONS.items() if text == report.stop_reason)
    close[4:] = [_grain(s.market.remaining), _coins(released), reason]
    debit[7] = _grain(use.quantity)
    record = report.food
    food[6:8] = [_grain(record.fact.consumed), _grain(record.fact.deficit)]
    outcome[5] = _coins(end.continuation.treasury)
    summary[5:8] = [_grain(record.delivered), _coins(record.spent), _coins(report.limit)]
    summary[9:] = [_coins(report.treasury), reason]
    return p


def _project(u: Document, start: State, end: _YearCandidate | None) -> Document:
    versions = [_sections(u, start, 0)]
    if end is not None:
        versions.append(_second(u, start, end))
    return envelope(u, versions)


def _state(scene: Campaign, p: Parts, start: State | None) -> tuple[State, _YearCandidate | None]:
    first, second = scene.farmers, scene.townspeople
    clock, cash, z, market, people, info = (
        p[k][0] for k in ("clock", "cash", "stock", "market", "people", "delivery")
    )
    branch = scene.treasury.origin
    opening = Opening(Version(branch, integer(clock[2])), clock[0][1].encode("ascii"))
    decisions: tuple[Decision, ...] = ()
    sales: tuple[GrainSale, ...] = ()
    report = reserve = released = use = None
    if start is not None:
        pos = Position(start.time.opening, 1)
        request = p["input"][0][1]
        plan = AidPlan(PlanKey(pos.opening), scene.crown, request[3], Coins(integer(request[4])))
        decisions = (Decision(pos, plan),)
        bind, limit, *rows, close, debit, food, result, summary, _ = p["facts"]
        terms = AidConditions(pos, bind[4], Coins(integer(bind[5])))
        reserve = SpendingLimit(pos, Coins(integer(limit[4])))
        sales = tuple(GrainSale(pos, integer(r[4]), r[5], first.household, second.household,
                                scene.treasury, first.account, PricePerMeasure(integer(r[11]))) for r in rows)
        released = Coins(integer(close[5]))
        use = RationUse(pos, integer(debit[4]), second.group, second.household, Measures(integer(debit[7])))
        fact = FoodFact(pos, integer(food[4]), second.group, Measures(integer(food[6])), Measures(integer(food[7])))
        outcome = Continuation(integer(result[3]), fact, Coins(integer(result[5])))
        record = FoodRecord(start.information, Measures(integer(summary[5])), Coins(integer(summary[6])), fact)
        report = YearReport(record, Coins(integer(summary[7])), first.group,
                            Coins(integer(summary[9])), _REASONS[summary[10]])
    s = State(
        scene,
        Timekeeping(opening, integer(clock[1]), integer(clock[2]), decisions),
        Government(scene.crown, p["government"][0][1]),
        Finance(Account(scene.treasury, Coins(integer(cash[1]))),
                Account(first.account, Coins(integer(cash[3]))),
                Account(second.account, Coins(integer(cash[5]))), reserve, sales, released),
        Stocks(first.household, Measures(integer(z[1])), second.household, Measures(integer(z[3])), sales, use),
        Market(first.household, Measures(integer(market[1])), PricePerMeasure(integer(market[2])), sales, market[3]),
        Population(second.group, Measures(integer(people[1]))),
        CrownSummary(opening, integer(info[2]), scene.crown, info[4], Coins(integer(info[5])),
                     PricePerMeasure(integer(info[6])), Measures(integer(info[7])), report),
    )
    return s, None if start is None else _YearCandidate(terms, outcome, s)


def _restore(obj: Document) -> tuple[State, _YearCandidate | None]:
    u, history = obj["campaign"], obj["history"]
    scene = Campaign.g1(StartKey(CampaignId(integer(u["root"][0]))))
    start, _ = _state(scene, history[0]["parts"], None)
    end = _state(scene, history[1]["parts"], start)[1] if len(history) == 2 else None
    check_history(start, end)
    # Проверяет также цену платежа, остатки до каждой выдачи и все повторные ссылки.
    require(_project(u, start, end) == obj, "Обратная проекция движений")
    return start, end


def decode_g1(raw: bytes) -> tuple[State, _YearCandidate | None]:
    return _restore(read(raw))


def _same(actual: object, known: object) -> None:
    # Не полагаться на True == 1, в том числе внутри сокращённых ID.
    require(type(actual) is type(known), "Тип поля G1")
    if type(known) is tuple and type(actual) is tuple:
        for a, b in zip(actual, known, strict=True):
            _same(a, b)
    elif is_dataclass(known):
        for field in fields(known):
            _same(getattr(actual, field.name), getattr(known, field.name))
    else:
        require(actual == known, "Значение поля G1")


def encode_g1(start: State, end: _YearCandidate | None = None) -> bytes:
    """Проекция согласованных значений. Авторизацию пакета перед записью выполняет T14."""
    scene = start.campaign
    for s in (start,) if end is None else (start, end.state):
        require(type(s) is State and type(s.time.decisions) is tuple and len(s.time.decisions) <= 1,
                "Граница G1")
        for movements in (s.finance.payments, s.stocks.deliveries, s.market.sales):
            require(type(movements) is tuple and len(movements) <= 4, "Продажи G1")
        _grain(s.campaign.food_need)
        _grain(s.population.need)
    require(start.information.report is None, "Отчёт в A1")
    data = [scene.province, _coins(scene.initial_cash), _coins(start.finance.commune.balance),
            _coins(start.finance.artel.balance), _grain(scene.free_grain), _grain(start.stocks.ration),
            _grain(scene.food_need), _price(scene.price),
            [[["group", i], ["house", i], ["account", i]] for i in ("1", "2")],
            ["account", "0"], [["ruler", "1", "1"], ["mandate", "1", "1"]]]
    u = conditions(scene.treasury.origin.campaign.number, data)
    raw = encode(_project(u, start, end))
    _same((start, end), decode_g1(raw))
    return raw
