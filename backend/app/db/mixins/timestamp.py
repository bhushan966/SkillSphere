"""
Timestamp mixin.

Provides automatic created_at and updated_at timestamps.
"""

from datetime import datetime
from typing import Annotated

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class TimestampMixin:
    """
    Adds creation and update timestamps.
    """

    created_at: Mapped[Annotated[datetime, "Creation Timestamp"]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[Annotated[datetime, "Update Timestamp"]] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )