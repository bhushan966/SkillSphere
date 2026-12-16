"""
Password hashing utilities.

Provides functions for securely hashing and verifying user passwords
using the Argon2 algorithm.
"""

from pwdlib import PasswordHash

# Configure the password hasher using the recommended defaults.
password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """
    Hash a plain-text password.

    Args:
        password: The user's plain-text password.

    Returns:
        The hashed password.
    """
    return password_hasher.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """
    Verify a plain-text password against its hash.

    Args:
        password: The plain-text password.
        hashed_password: The stored password hash.

    Returns:
        True if the password is valid, otherwise False.
    """
    return password_hasher.verify(password, hashed_password)