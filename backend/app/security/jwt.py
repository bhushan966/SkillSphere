"""
JWT security utilities.

Handles creation and decoding of access and refresh tokens.
"""

from datetime import datetime
from datetime import timedelta
from datetime import timezone
from typing import Any

import jwt

from app.core.config import settings


def _create_token(
    subject: str,
    token_type: str,
    expires_delta: timedelta,
) -> str:
    """
    Create a signed JWT.
    """

    now = datetime.now(timezone.utc)

    payload: dict[str, Any] = {
        "sub": subject,
        "type": token_type,
        "iat": now,
        "exp": now + expires_delta,
    }

    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM,
    )


def create_access_token(
    subject: str,
) -> str:
    """
    Create a short-lived access token.
    """

    return _create_token(
        subject=subject,
        token_type="access",
        expires_delta=timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
        ),
    )


def create_refresh_token(
    subject: str,
) -> str:
    """
    Create a long-lived refresh token.
    """

    return _create_token(
        subject=subject,
        token_type="refresh",
        expires_delta=timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS,
        ),
    )


def decode_token(
    token: str,
) -> dict[str, Any]:
    """
    Decode and validate a JWT.

    Raises:
        jwt.InvalidTokenError:
            If the token is invalid or expired.
    """

    return jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM],
    )