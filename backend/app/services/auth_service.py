"""
Authentication service.

Contains business logic for user registration and login.
"""

from datetime import datetime, timezone
from uuid import UUID

import jwt
from fastapi import HTTPException, status

from app.models.refresh_token import RefreshToken
from app.models.user import User
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TokenResponse,
)
from app.security.hashing import hash_password, verify_password
from app.security.jwt import (
    create_access_token,
    create_refresh_token,
    decode_token,
)
from app.security.token_hashing import hash_refresh_token


class AuthService:
    """
    Service responsible for authentication operations.
    """

    def __init__(
        self,
        user_repository: UserRepository,
        refresh_token_repository: RefreshTokenRepository,
    ) -> None:
        self.user_repository = user_repository
        self.refresh_token_repository = refresh_token_repository

    async def register(
        self,
        request: RegisterRequest,
    ) -> TokenResponse:
        """
        Register a new user.
        """

        existing_user = await self.user_repository.get_by_email(
            request.email,
        )

        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email is already registered.",
            )

        user = User(
            email=request.email,
            password_hash=hash_password(request.password),
            first_name=request.first_name,
            last_name=request.last_name,
        )

        user = await self.user_repository.create(user)

        access_token = create_access_token(
            subject=str(user.id),
        )

        refresh_token = await self._create_refresh_token(
            user_id=user.id,
        )

        await self.user_repository.session.commit()

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    async def login(
        self,
        request: LoginRequest,
    ) -> TokenResponse:
        """
        Authenticate an existing user.
        """

        user = await self.user_repository.get_by_email(
            request.email,
        )

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password.",
            )

        if not verify_password(
            request.password,
            user.password_hash,
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password.",
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive.",
            )

        user.last_login_at = datetime.now(timezone.utc)

        await self.user_repository.update(user)

        access_token = create_access_token(
            subject=str(user.id),
        )

        refresh_token = await self._create_refresh_token(
            user_id=user.id,
        )

        await self.user_repository.session.commit()

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    async def refresh_access_token(
        self,
        request: RefreshTokenRequest,
    ) -> TokenResponse:
        """
        Create a new access token using a valid refresh token.
        """

        try:
            payload = decode_token(
                request.refresh_token,
            )
        except jwt.InvalidTokenError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        subject = payload.get("sub")

        if subject is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        try:
            user_id = UUID(subject)
        except (ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token_hash = hash_refresh_token(
            request.refresh_token,
        )

        stored_token = (
            await self.refresh_token_repository.get_by_token_hash(
                token_hash,
            )
        )

        if stored_token is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token has been revoked or does not exist.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if stored_token.is_revoked:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token has been revoked.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if stored_token.expires_at <= datetime.now(timezone.utc):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token has expired.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if stored_token.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        user = await self.user_repository.get_by_id(
            user_id,
        )

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive.",
            )

        access_token = create_access_token(
            subject=str(user.id),
        )

        return TokenResponse(
            access_token=access_token,
            refresh_token=request.refresh_token,
        )

    async def _create_refresh_token(
        self,
        user_id: UUID,
    ) -> str:
        """
        Create and persist a refresh token.

        Only the hash of the token is stored in the database.
        """

        refresh_token = create_refresh_token(
            subject=str(user_id),
        )

        token_hash = hash_refresh_token(
            refresh_token,
        )

        payload = decode_token(
            refresh_token,
        )

        expires_at = datetime.fromtimestamp(
            payload["exp"],
            tz=timezone.utc,
        )

        refresh_token_record = RefreshToken(
            user_id=user_id,
            token_hash=token_hash,
            expires_at=expires_at,
        )

        await self.refresh_token_repository.create(
            refresh_token_record,
        )

        return refresh_token

    async def logout(
    self,
    request: RefreshTokenRequest,
    ) -> None:
        """
        Revoke the provided refresh token.
        """

        try:
            payload = decode_token(
                request.refresh_token,
            )
        except jwt.InvalidTokenError:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        token_hash = hash_refresh_token(
            request.refresh_token,
        )

        stored_token = (
            await self.refresh_token_repository.get_by_token_hash(
                token_hash,
            )
        )

        if stored_token is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token not found.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        if stored_token.is_revoked:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token has already been revoked.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        stored_token = await self.refresh_token_repository.revoke(
            stored_token,
        )

        await self.user_repository.session.commit()