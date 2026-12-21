from uuid import uuid4

from sqlalchemy import inspect
from sqlalchemy.orm import MANYTOONE, ONETOMANY

import pytest
from sqlalchemy.exc import IntegrityError

from envirobase.db.models import (
    Organization,
    OrganizationalUnit,
)


def test_create_organization(session):
    organization = Organization(
        organization_code="AEP",
        organization_name="American Electric Power",
    )

    session.add(organization)
    session.commit()

    assert organization.organization_id is not None
    assert organization.organization_code == "AEP"


def test_organization_code_must_be_unique(session):
    session.add_all(
        [
            Organization(
                organization_code="AEP",
                organization_name="American Electric Power",
            ),
            Organization(
                organization_code="AEP",
                organization_name="Duplicate Organization",
            ),
        ]
    )

    with pytest.raises(IntegrityError):
        session.commit()


def test_organization_hierarchy(session):
    parent = Organization(
        organization_code="AEP",
        organization_name="American Electric Power",
    )

    child = Organization(
        organization_code="OPERATING",
        organization_name="Operating Company",
        parent=parent,
    )

    session.add_all([parent, child])
    session.commit()

    assert child.parent == parent
    assert child in parent.children


def test_organization_cannot_be_own_parent(session):
    organization_id = uuid4()

    organization = Organization(
        organization_id=organization_id,
        organization_code="INVALID",
        organization_name="Invalid Organization",
        parent_organization_id=organization_id,
    )

    session.add(organization)

    with pytest.raises(IntegrityError):
        session.commit()


def test_organizational_unit_cannot_reference_another_organization(session):
    organization_a = Organization(
        organization_code="ORG_A",
        organization_name="Organization A",
    )

    organization_b = Organization(
        organization_code="ORG_B",
        organization_name="Organization B",
    )

    session.add_all([organization_a, organization_b])
    session.flush()

    parent = OrganizationalUnit(
        organization_id=organization_a.organization_id,
        unit_code="PARENT",
        unit_name="Parent Unit",
    )

    session.add(parent)
    session.flush()

    child = OrganizationalUnit(
        organization_id=organization_b.organization_id,
        parent_unit_id=parent.organizational_unit_id,
        unit_code="CHILD",
        unit_name="Child Unit",
    )

    session.add(child)

    with pytest.raises(IntegrityError):
        session.commit()

def test_organizational_unit_parent_relationship(session):
    organization = Organization(
        organization_code="AEP",
        organization_name="American Electric Power",
    )

    parent = OrganizationalUnit(
        organization=organization,
        unit_code="ENV",
        unit_name="Environmental Services",
    )

    child = OrganizationalUnit(
        organization=organization,
        unit_code="CCR",
        unit_name="CCR Compliance",
        parent=parent,
    )

    session.add_all([organization, parent, child])
    session.commit()

    assert child.parent_unit_id == parent.organizational_unit_id
    assert child.organization_id == organization.organization_id
    assert child.parent == parent

def test_organizational_unit_relationship_after_reload(session):
    organization = Organization(
        organization_code="AEP",
        organization_name="American Electric Power",
    )

    parent = OrganizationalUnit(
        organization=organization,
        unit_code="ENV",
        unit_name="Environmental Services",
    )

    child = OrganizationalUnit(
        organization=organization,
        unit_code="CCR",
        unit_name="CCR Compliance",
        parent=parent,
    )

    session.add_all([organization, parent, child])
    session.commit()

    child_id = child.organizational_unit_id

    session.expire_all()

    reloaded = session.get(OrganizationalUnit, child_id)

    assert reloaded is not None
    assert reloaded.parent is not None
    assert reloaded.parent.unit_code == "ENV"

def test_organizational_unit_relationship_directions():
    mapper = inspect(OrganizationalUnit)

    assert mapper.relationships["parent"].direction == MANYTOONE
    assert mapper.relationships["children"].direction == ONETOMANY