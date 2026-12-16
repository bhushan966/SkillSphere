"""
Organization model.

Represents a tenant within the SkillSphere ecosystem.
Every user, team, project, and AI resource belongs to an organization.
"""

from sqlalchemy import Boolean, true
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.constants import (
    DESCRIPTION_MAX_LENGTH,
    NAME_MAX_LENGTH,
    SLUG_MAX_LENGTH,
)
from app.models.base import BaseModel
from sqlalchemy.orm import relationship

from typing import TYPE_CHECKING
from sqlalchemy.orm import relationship

if TYPE_CHECKING:
    from app.models.organization_membership import OrganizationMembership



class Organization(BaseModel):
    """
    Organization entity.
    """

    __tablename__ = "organizations"

    name: Mapped[str] = mapped_column(
        String(NAME_MAX_LENGTH),
        nullable=False,
        index=True,
    )

    slug: Mapped[str] = mapped_column(
        String(SLUG_MAX_LENGTH),
        nullable=False,
        unique=True,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        String(DESCRIPTION_MAX_LENGTH),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
    Boolean,
    default=True,
    server_default=true(),
    nullable=False,
)

    memberships: Mapped[list["OrganizationMembership"]] = relationship(
    back_populates="organization",
    cascade="all, delete-orphan",
)