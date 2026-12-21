from __future__ import annotations

from datetime import UTC, datetime
from typing import ClassVar
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    SmallInteger,
    String,
    UniqueConstraint,
    Uuid,
    and_,
)
from sqlalchemy.orm import (
    Mapped,
    foreign,
    mapped_column,
    relationship,
    remote,
)

from envirobase.db.base import Base


def utc_now() -> datetime:
    """Return the current UTC timestamp."""
    return datetime.now(UTC)


class OrganizationType(Base):
    __tablename__ = "organization_type"
    __table_args__: ClassVar[dict[str, str]] = {"schema": "core"}

    organization_type_id: Mapped[int] = mapped_column(
        SmallInteger,
        primary_key=True,
        autoincrement=True,
    )

    organization_type_code: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    organization_type_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )


class Organization(Base):
    __tablename__ = "organization"

    __table_args__ = (
        CheckConstraint(
            "parent_organization_id IS NULL "
            "OR parent_organization_id <> organization_id",
            name="ck_organization_not_own_parent",
        ),
        {"schema": "core"},
    )

    organization_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    organization_code: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False,
    )

    organization_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    organization_type_id: Mapped[int | None] = mapped_column(
        ForeignKey("core.organization_type.organization_type_id"),
        nullable=True,
    )

    parent_organization_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("core.organization.organization_id"),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        onupdate=utc_now,
        nullable=False,
    )

    parent: Mapped[Organization | None] = relationship(
        "Organization",
        remote_side=[organization_id],
        back_populates="children",
    )

    children: Mapped[list[Organization]] = relationship(
        "Organization",
        back_populates="parent",
    )

    organizational_units: Mapped[list[OrganizationalUnit]] = relationship(
        "OrganizationalUnit",
        back_populates="organization",
    )


class OrganizationalUnit(Base):
    __tablename__ = "organizational_unit"

    __table_args__ = (
        UniqueConstraint(
            "organization_id",
            "unit_code",
            name="uq_organizational_unit_code",
        ),
        UniqueConstraint(
            "organization_id",
            "organizational_unit_id",
            name="uq_organizational_unit_org_id",
        ),
        ForeignKeyConstraint(
            ["organization_id", "parent_unit_id"],
            [
                "core.organizational_unit.organization_id",
                "core.organizational_unit.organizational_unit_id",
            ],
            name="fk_organizational_unit_parent_same_org",
        ),
        CheckConstraint(
            "parent_unit_id IS NULL OR parent_unit_id <> organizational_unit_id",
            name="ck_organizational_unit_not_own_parent",
        ),
        {"schema": "core"},
    )

    organizational_unit_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    organization_id: Mapped[UUID] = mapped_column(
        ForeignKey("core.organization.organization_id"),
        nullable=False,
    )

    parent_unit_id: Mapped[UUID | None] = mapped_column(
        Uuid(as_uuid=True),
        nullable=True,
    )

    unit_code: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    unit_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    organization: Mapped[Organization] = relationship(
        "Organization",
        back_populates="organizational_units",
    )

    parent: Mapped[OrganizationalUnit | None] = relationship(
        "OrganizationalUnit",
        primaryjoin=lambda: and_(
            OrganizationalUnit.organization_id
            == remote(OrganizationalUnit.organization_id),
            foreign(OrganizationalUnit.parent_unit_id)
            == remote(OrganizationalUnit.organizational_unit_id),
        ),
        viewonly=False,
    )

    children: Mapped[list[OrganizationalUnit]] = relationship(
        "OrganizationalUnit",
        primaryjoin=lambda: and_(
            OrganizationalUnit.organization_id
            == remote(OrganizationalUnit.organization_id),
            OrganizationalUnit.organizational_unit_id
            == foreign(OrganizationalUnit.parent_unit_id),
        ),
        viewonly=True,
    )
