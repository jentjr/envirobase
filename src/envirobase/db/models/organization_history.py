"""Historical organization and organizational unit relationships."""

from __future__ import annotations

from datetime import UTC, date, datetime
from typing import ClassVar
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Integer,
    String,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from envirobase.db.base import Base
from envirobase.db.models.organization import Organization, OrganizationalUnit


def utc_now() -> datetime:
    """Return the current UTC timestamp."""
    return datetime.now(UTC)


class OrganizationRelationshipType(Base):
    """Controlled vocabulary for organization relationships."""

    __tablename__ = "organization_relationship_type"
    __table_args__: ClassVar[dict[str, str]] = {"schema": "core"}

    organization_relationship_type_id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    relationship_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    relationship_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        String(1000),
    )


class OrganizationParentHistory(Base):
    """Effective-dated parent relationships between organizations."""

    __tablename__ = "organization_parent_history"

    __table_args__ = (
        CheckConstraint(
            "parent_organization_id <> child_organization_id",
            name="ck_org_parent_history_not_self",
        ),
        CheckConstraint(
            "effective_end_date IS NULL OR effective_end_date > effective_start_date",
            name="ck_org_parent_history_dates",
        ),
        UniqueConstraint(
            "child_organization_id",
            "parent_organization_id",
            "organization_relationship_type_id",
            "effective_start_date",
            name="uq_org_parent_history_start",
        ),
        {"schema": "core"},
    )

    organization_parent_history_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    child_organization_id: Mapped[UUID] = mapped_column(
        ForeignKey("core.organization.organization_id"),
        nullable=False,
    )

    parent_organization_id: Mapped[UUID] = mapped_column(
        ForeignKey("core.organization.organization_id"),
        nullable=False,
    )

    organization_relationship_type_id: Mapped[int] = mapped_column(
        ForeignKey(
            "core.organization_relationship_type.organization_relationship_type_id"
        ),
        nullable=False,
    )

    effective_start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    effective_end_date: Mapped[date | None] = mapped_column(
        Date,
    )

    change_reason: Mapped[str | None] = mapped_column(
        String(1000),
    )

    source_reference: Mapped[str | None] = mapped_column(
        String(500),
    )

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    child: Mapped[Organization] = relationship(
        "Organization",
        foreign_keys=[child_organization_id],
    )

    parent: Mapped[Organization] = relationship(
        "Organization",
        foreign_keys=[parent_organization_id],
    )

    relationship_type: Mapped[OrganizationRelationshipType] = relationship(
        "OrganizationRelationshipType",
    )


class OrganizationalUnitParentHistory(Base):
    """Effective-dated parent relationships between organizational units."""

    __tablename__ = "organizational_unit_parent_history"

    __table_args__ = (
        ForeignKeyConstraint(
            ["organization_id", "child_unit_id"],
            [
                "core.organizational_unit.organization_id",
                "core.organizational_unit.organizational_unit_id",
            ],
            name="fk_unit_history_child_same_org",
        ),
        ForeignKeyConstraint(
            ["organization_id", "parent_unit_id"],
            [
                "core.organizational_unit.organization_id",
                "core.organizational_unit.organizational_unit_id",
            ],
            name="fk_unit_history_parent_same_org",
        ),
        CheckConstraint(
            "parent_unit_id <> child_unit_id",
            name="ck_unit_parent_history_not_self",
        ),
        CheckConstraint(
            "effective_end_date IS NULL OR effective_end_date > effective_start_date",
            name="ck_unit_parent_history_dates",
        ),
        {"schema": "core"},
    )

    organizational_unit_parent_history_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    organization_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        nullable=False,
    )

    child_unit_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        nullable=False,
    )

    parent_unit_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        nullable=False,
    )

    organization_relationship_type_id: Mapped[int] = mapped_column(
        ForeignKey(
            "core.organization_relationship_type.organization_relationship_type_id"
        ),
        nullable=False,
    )

    effective_start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    effective_end_date: Mapped[date | None] = mapped_column(
        Date,
    )

    change_reason: Mapped[str | None] = mapped_column(
        String(1000),
    )

    recorded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    child: Mapped[OrganizationalUnit] = relationship(
        "OrganizationalUnit",
        foreign_keys=[child_unit_id],
        viewonly=True,
    )

    parent: Mapped[OrganizationalUnit] = relationship(
        "OrganizationalUnit",
        foreign_keys=[parent_unit_id],
        viewonly=True,
    )
