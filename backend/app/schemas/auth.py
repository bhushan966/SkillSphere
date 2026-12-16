"""
Authentication schemas.

Defines request and response models used by the authentication API.
"""

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import EmailStr
from pydantic import Field
from uuid import UUID

from app.core.constants import (
    NAME_MAX_LENGTH,
)


PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 128


class RegisterRequest(BaseModel):
    """
    Request model for user registration.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    email: EmailStr

    password: str = Field(
        min_length=PASSWORD_MIN_LENGTH,
        max_length=PASSWORD_MAX_LENGTH,
    )

    first_name: str = Field(
        min_length=1,
        max_length=NAME_MAX_LENGTH,
    )

    last_name: str = Field(
        min_length=1,
        max_length=NAME_MAX_LENGTH,
    )


class LoginRequest(BaseModel):
    """
    Request model for user login.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    email: EmailStr

    password: str = Field(
        min_length=PASSWORD_MIN_LENGTH,
        max_length=PASSWORD_MAX_LENGTH,
    )


class TokenResponse(BaseModel):
    """
    Authentication token response.
    """

    access_token: str
    refresh_token: str
    token_type: str = "Bearer"


class RefreshTokenRequest(BaseModel):
    """
    Request model for refreshing an access token.
    """

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    refresh_token: str = Field(
        min_length=1,
    )


class TokenPayload(BaseModel):
    """
    JWT payload after validation.
    """

    sub: str
    type: str
    exp: int
    iat: int

class UserResponse(BaseModel):
    """
    Public representation of an authenticated user.
    """

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID
    email: EmailStr
    first_name: str
    last_name: str
    display_name: str | None
    avatar_url: str | None
    email_verified: bool
    is_active: bool