"""
Refresh token model.

Stores server-side refresh-token state so refresh tokens
can be revoked during logout.
"""

from datetime import datetime
from uuid import UUID

from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from app.models.base import BaseModel

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User


REFRESH_TOKEN_HASH_MAX_LENGTH = 255


class RefreshToken(BaseModel):
    """
    Persistent refresh-token record.

    The raw refresh token is never stored in the database.
    Only its hash is persisted.
    """

    __tablename__ = "refresh_tokens"

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    token_hash: Mapped[str] = mapped_column(
        String(REFRESH_TOKEN_HASH_MAX_LENGTH),
        unique=True,
        nullable=False,
        index=True,
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    is_revoked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="false",
        nullable=False,
    )

    user: Mapped["User"] = relationship(
        back_populates="refresh_tokens",
    )

    def __repr__(self) -> str:
        return (
            f"RefreshToken("
            f"id={self.id}, "
            f"user_id={self.user_id}, "
            f"is_revoked={self.is_revoked}"
            f")"
        )