"""
Base model for all SkillSphere database models.
"""

from app.db.base import Base
from app.db.mixins.timestamp import TimestampMixin
from app.db.mixins.uuid import UUIDMixin


class BaseModel(
    UUIDMixin,
    TimestampMixin,
    Base,
):
    """
    Base model inherited by every database model.
    """

    __abstract__ = True