"""Идентичность VS1. Значения не выдают прав и не выделяют номера."""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import final


def _number(value: int) -> None:
    if type(value) is not int:
        raise TypeError("Номер должен быть целым")
    if value < 0:
        raise ValueError("Отрицательный номер")


def _require_type(value: object, kind: type) -> None:
    if type(value) is not kind:
        raise TypeError(f"Ожидался {kind.__name__}")


@dataclass(frozen=True, slots=True)
class CampaignId:
    number: int

    def __post_init__(self) -> None:
        _number(self.number)


@dataclass(frozen=True, slots=True)
class BranchId:
    campaign: CampaignId
    generation: int
    local: int

    def __post_init__(self) -> None:
        _require_type(self.campaign, CampaignId)
        _number(self.generation)
        _number(self.local)


@dataclass(frozen=True, slots=True)
class Version:
    branch: BranchId
    number: int

    def __post_init__(self) -> None:
        _require_type(self.branch, BranchId)
        _number(self.number)


@dataclass(frozen=True, slots=True)
class Opening:
    version: Version
    origin: bytes  # Неизменяемое обозначение происхождения готового A.

    def __post_init__(self) -> None:
        _require_type(self.version, Version)
        _require_type(self.origin, bytes)
        if not self.origin:
            raise ValueError("Нет происхождения открытия")


@dataclass(frozen=True, slots=True)
class StartKey:
    campaign: CampaignId

    def __post_init__(self) -> None:
        _require_type(self.campaign, CampaignId)

    @property
    def root(self) -> Version:
        """Для каждой C локальный ключ корня равен нулю в поколении 0."""
        return Version(BranchId(self.campaign, 0, 0), 0)


@dataclass(frozen=True, slots=True)
class PlanKey:
    opening: Opening

    def __post_init__(self) -> None:
        _require_type(self.opening, Opening)

    def require_for(self, expected: Version, current: Opening) -> None:
        """Сверить область ключа с переданными V и O до проверки содержания."""
        _require_type(expected, Version)
        _require_type(current, Opening)
        if self.opening.version != expected or self.opening != current:
            raise ValueError("План относится к другой версии или открытию")


@dataclass(frozen=True, slots=True)
class _ParticipantId:
    origin: BranchId
    number: int

    def __post_init__(self) -> None:
        _require_type(self.origin, BranchId)
        _number(self.number)


@final
class GroupId(_ParticipantId):
    __slots__ = ()


@final
class HouseholdId(_ParticipantId):
    __slots__ = ()


@final
class AccountId(_ParticipantId):
    __slots__ = ()


@final
class RulerId(_ParticipantId):
    __slots__ = ()


@final
class MandateId(_ParticipantId):
    __slots__ = ()


type ParticipantId = GroupId | HouseholdId | AccountId | RulerId | MandateId


@dataclass(frozen=True, slots=True)
class Reference[T: ParticipantId]:
    participant: T
    revision: int

    def __post_init__(self) -> None:
        if type(self.participant) not in (GroupId, HouseholdId, AccountId, RulerId, MandateId):
            raise TypeError("Ожидалось обозначение участника")
        _number(self.revision)

    def resolve(self, kind: type[T], branch: BranchId, known: Mapping[T, int]) -> T:
        """В VS1 нет развилок. Владелец передаёт известные ID и редакции определений."""
        _require_type(self.participant, kind)
        _require_type(branch, BranchId)
        if self.participant.origin != branch:
            raise ValueError("Чужая ветвь")
        if self.participant not in known:
            raise ValueError("Неизвестный участник")
        revision = known[self.participant]
        _number(revision)
        if self.revision != revision:
            raise ValueError("Другая редакция определения")
        return self.participant
