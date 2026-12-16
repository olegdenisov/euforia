from dataclasses import FrozenInstanceError
from typing import Any

import pytest

from euforia.identity import (
    AccountId,
    BranchId,
    CampaignId,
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

CAMPAIGN = CampaignId(1)
BRANCH = BranchId(CAMPAIGN, 0, 0)
ROOT = Version(BRANCH, 0)
OPENING = Opening(ROOT, b"source-A")


def test_root_and_keys() -> None:
    start = StartKey(CAMPAIGN)
    assert start.root == ROOT
    assert start == StartKey(CampaignId(1))
    other = StartKey(CampaignId(2))
    assert start != other and start.root != other.root
    plan = PlanKey(OPENING)
    repeated = Opening(start.root, b"source-A")
    plan.require_for(ROOT, repeated)
    assert plan == PlanKey(repeated)
    assert len({start, plan, CAMPAIGN, BRANCH, ROOT, OPENING}) == 6
    with pytest.raises(FrozenInstanceError):
        setattr(plan.opening.version.branch, "generation", 1)
    assert plan == PlanKey(repeated)


@pytest.mark.parametrize(
    "foreign",
    [
        Opening(Version(BranchId(CampaignId(2), 0, 0), 0), b"source-A"),
        Opening(Version(BranchId(CAMPAIGN, 1, 0), 0), b"source-A"),
        Opening(Version(BranchId(CAMPAIGN, 0, 1), 0), b"source-A"),
        Opening(Version(BRANCH, 1), b"source-A"),
        Opening(ROOT, b"source-B"),
    ],
    ids=["campaign", "generation", "branch", "version", "origin"],
)
def test_foreign_opening(foreign: Opening) -> None:
    own = PlanKey(OPENING)
    assert own != PlanKey(foreign)
    with pytest.raises(ValueError):
        PlanKey(foreign).require_for(ROOT, OPENING)
    with pytest.raises(ValueError):
        own.require_for(ROOT, foreign)
    own.require_for(ROOT, OPENING)


def test_wrong_expected_version() -> None:
    with pytest.raises(ValueError):
        PlanKey(OPENING).require_for(Version(BRANCH, 1), OPENING)


def test_participant_kinds() -> None:
    group = GroupId(BRANCH, 1)
    household = HouseholdId(BRANCH, 1)
    ids = {group, household, AccountId(BRANCH, 1), RulerId(BRANCH, 1), MandateId(BRANCH, 1)}
    assert len(ids) == 5
    assert len({Reference(group, 1), Reference(household, 1)}) == 2
    link = Reference(group, 1)
    assert link.resolve(GroupId, BRANCH, {GroupId(BRANCH, 1): 1}) == group
    wrong_kind: Any = HouseholdId
    with pytest.raises(TypeError):
        link.resolve(wrong_kind, BRANCH, {group: 1})


def test_reference_scope() -> None:
    group = GroupId(BRANCH, 1)
    link = Reference(group, 1)
    known = {group: 1}
    for other in (BranchId(CampaignId(2), 0, 0), BranchId(CAMPAIGN, 1, 0), BranchId(CAMPAIGN, 0, 1)):
        assert group != GroupId(other, 1)
        with pytest.raises(ValueError):
            link.resolve(GroupId, other, known)
    with pytest.raises(ValueError):
        link.resolve(GroupId, BRANCH, {GroupId(BRANCH, 2): 1})
    with pytest.raises(ValueError):
        link.resolve(GroupId, BRANCH, {group: 2})
    assert link.resolve(GroupId, BRANCH, known) == group
    assert known == {group: 1}


def test_wrong_id_type() -> None:
    wrong: Any = GroupId(BRANCH, 1)
    with pytest.raises(TypeError):
        BranchId(wrong, 0, 0)
    with pytest.raises(TypeError):
        StartKey(wrong)
    with pytest.raises(TypeError):
        PlanKey(wrong)
    with pytest.raises(TypeError):
        Version(wrong, 0)
    with pytest.raises(TypeError):
        Opening(wrong, b"source")
    with pytest.raises(TypeError):
        AccountId(wrong, 1)
    wrong = CAMPAIGN
    with pytest.raises(TypeError):
        Reference(wrong, 1)


def test_invalid_values() -> None:
    for bad in (False, 1.0, "0"):
        number: Any = bad
        with pytest.raises(TypeError):
            CampaignId(number)
    with pytest.raises(ValueError):
        BranchId(CAMPAIGN, -1, 0)
    with pytest.raises(ValueError):
        Version(BRANCH, -1)
    with pytest.raises(ValueError):
        Opening(ROOT, b"")
    mutable: Any = bytearray(b"source")
    with pytest.raises(TypeError):
        Opening(ROOT, mutable)
    with pytest.raises(ValueError):
        Reference(GroupId(BRANCH, 1), -1)
