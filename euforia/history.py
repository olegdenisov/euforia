"""Подготовка по сохранённому входу. Без обхода истории и публикации."""

from .g1 import AidPlan
from .simulation import State, _prepare_year, _YearCandidate


def prepare(start: State, plan: AidPlan) -> _YearCandidate:
    return _prepare_year(start, plan.author, plan)
