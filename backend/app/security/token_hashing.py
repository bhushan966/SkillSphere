"""
Refresh-token hashing utilities.

Provides deterministic hashing for refresh tokens before
they are persisted in the database.
"""

import hashlib


def hash_refresh_token(token: str) -> str:
    """
    Hash a refresh token using SHA-256.

    The raw refresh token is never stored in the database.
    """

    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()