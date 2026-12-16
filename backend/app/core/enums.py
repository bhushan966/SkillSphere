"""
Application-wide business enumerations.

All enums used throughout SkillSphere should be defined here.
"""

from enum import Enum


class StrEnum(str, Enum):
    """
    Base class for string-based enums.

    Allows enum members to behave like strings while
    retaining all Enum functionality.
    """

    def __str__(self) -> str:
        return self.value


class UserStatus(StrEnum):
    """
    User account status.
    """

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    SUSPENDED = "SUSPENDED"


class OrganizationStatus(StrEnum):
    """
    Organization lifecycle status.
    """

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    SUSPENDED = "SUSPENDED"


class OrganizationRole(StrEnum):
    """
    Organization membership roles.
    """

    OWNER = "OWNER"
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"
    VIEWER = "VIEWER"