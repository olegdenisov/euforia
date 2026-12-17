"""Черновик VS1. Подтверждение выбора здесь не означает фиксации года."""

from dataclasses import dataclass

from .g1 import AidPlan, Crown
from .identity import PlanKey
from .quantities import Coins
from .simulation import State, admit


@dataclass(frozen=True, slots=True)
class Draft:
    key: PlanKey
    author: Crown
    province: str
    limit: int


def check_draft(state: State, actor: Crown, draft: Draft) -> None:
    """Предварительная проверка не выдаёт решения для исполнения."""
    _checked_plan(state, actor, draft)


def confirm(state: State, actor: Crown, draft: Draft | None) -> AidPlan | None:
    """При отмене нет команды. Нулевой лимит требует явного выбора."""
    if draft is None:
        return None
    return _checked_plan(state, actor, draft)


def _checked_plan(state: State, actor: Crown, draft: Draft) -> AidPlan:
    if type(draft) is not Draft:
        raise TypeError("Нужен черновик помощи")
    state.government.require_right(actor, draft.author)
    plan = AidPlan(draft.key, draft.author, draft.province, Coins(draft.limit))
    return admit(state, actor, plan)
