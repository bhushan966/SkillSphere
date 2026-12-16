# Placeholder for authentication and authorization utilities.
"""
Security utilities for SkillSphere.

This module provides reusable security helpers such as password hashing
and password verification.
"""

from passlib.context import CryptContext

# ---------------------------------------------------------------------
# Password Hashing Configuration
# ---------------------------------------------------------------------

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
)


def hash_password(password: str) -> str:
    """
    Hash a plain text password.

    Args:
        password: Plain text password.

    Returns:
        Secure bcrypt hash.
    """
    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    Verify a password against its stored hash.

    Args:
        plain_password: Password entered by the user.
        hashed_password: Password hash stored in the database.

    Returns:
        True if the password is valid, otherwise False.
    """
    return pwd_context.verify(
        plain_password,
        hashed_password,
    )