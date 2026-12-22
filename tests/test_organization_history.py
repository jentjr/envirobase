"""Tests for historical organization relationships."""

from datetime import date

import pytest
from sqlalchemy.exc import IntegrityError

from envirobase.db.models import (
    Organization,
    OrganizationParentHistory,
    OrganizationRelationshipType,
)


@pytest.fixture
def relationship_type(session):
    relationship_type = OrganizationRelationshipType(
        relationship_code="LEGAL_PARENT",
        relationship_name="Legal parent organization",
    )

    session.add(relationship_type)
    session.flush()

    return relationship_type


@pytest.fixture
def organizations(session):
    parent = Organization(
        organization_code="PARENT",
        organization_name="Parent Organization",
    )

    child = Organization(
        organization_code="CHILD",
        organization_name="Child Organization",
    )

    session.add_all([parent, child])
    session.flush()

    return parent, child


def test_create_organization_parent_history(
    session,
    relationship_type,
    organizations,
):
    parent, child = organizations

    relationship = OrganizationParentHistory(
        child_organization_id=child.organization_id,
        parent_organization_id=parent.organization_id,
        organization_relationship_type_id=(
            relationship_type.organization_relationship_type_id
        ),
        effective_start_date=date(2026, 1, 1),
    )

    session.add(relationship)
    session.commit()

    assert relationship.organization_parent_history_id is not None
    assert relationship.parent.organization_code == "PARENT"
    assert relationship.child.organization_code == "CHILD"


def test_organization_cannot_be_own_parent(
    session,
    relationship_type,
    organizations,
):
    _, child = organizations

    relationship = OrganizationParentHistory(
        child_organization_id=child.organization_id,
        parent_organization_id=child.organization_id,
        organization_relationship_type_id=(
            relationship_type.organization_relationship_type_id
        ),
        effective_start_date=date(2026, 1, 1),
    )

    session.add(relationship)

    with pytest.raises(IntegrityError):
        session.commit()


def test_end_date_must_follow_start_date(
    session,
    relationship_type,
    organizations,
):
    parent, child = organizations

    relationship = OrganizationParentHistory(
        child_organization_id=child.organization_id,
        parent_organization_id=parent.organization_id,
        organization_relationship_type_id=(
            relationship_type.organization_relationship_type_id
        ),
        effective_start_date=date(2026, 1, 1),
        effective_end_date=date(2026, 1, 1),
    )

    session.add(relationship)

    with pytest.raises(IntegrityError):
        session.commit()


def test_multiple_relationship_types_are_allowed(
    session,
    relationship_type,
    organizations,
):
    parent, child = organizations

    management_type = OrganizationRelationshipType(
        relationship_code="MANAGEMENT",
        relationship_name="Management relationship",
    )

    session.add(management_type)
    session.flush()

    relationships = [
        OrganizationParentHistory(
            child_organization_id=child.organization_id,
            parent_organization_id=parent.organization_id,
            organization_relationship_type_id=relationship_type.organization_relationship_type_id,
            effective_start_date=date(2026, 1, 1),
        ),
        OrganizationParentHistory(
            child_organization_id=child.organization_id,
            parent_organization_id=parent.organization_id,
            organization_relationship_type_id=management_type.organization_relationship_type_id,
            effective_start_date=date(2026, 1, 1),
        ),
    ]

    session.add_all(relationships)
    session.commit()

    assert len(relationships) == 2
