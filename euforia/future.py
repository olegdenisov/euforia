"""Вход следующего выбора. Само чтение этот код не вызывает."""

from .application import Draft, confirm
from .g1 import AidPlan
from .identity import PlanKey
from .simulation import State


def choice(state: State, amount: int) -> AidPlan | None:
    actor = state.government.crown
    draft = Draft(PlanKey(state.time.opening), actor, state.campaign.province, amount)
    return confirm(state, actor, draft)
