"""
Authentication API endpoints.
"""

from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.dependencies import get_db_session
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.repositories.refresh_token_repository import RefreshTokenRepository
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import AuthService


router = APIRouter()


@router.post(
    "/register",
    response_model=TokenResponse,
    status_code=201,
    summary="Register a new user",
)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(get_db_session),
) -> TokenResponse:
    """
    Register a new SkillSphere user.
    """

    user_repository = UserRepository(db)

    refresh_token_repository = RefreshTokenRepository(db)

    service = AuthService(
        user_repository=user_repository,
        refresh_token_repository=refresh_token_repository,
    )

    return await service.register(request)


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Authenticate a user",
)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db_session),
) -> TokenResponse:
    """
    Authenticate an existing user.
    """

    user_repository = UserRepository(db)

    refresh_token_repository = RefreshTokenRepository(db)

    service = AuthService(
        user_repository=user_repository,
        refresh_token_repository=refresh_token_repository,
    )

    return await service.login(request)


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current authenticated user",
)
async def get_me(
    current_user: User = Depends(get_current_user),
) -> UserResponse:
    """
    Return the currently authenticated user.
    """

    return current_user


@router.post(
    "/refresh",
    response_model=TokenResponse,
    summary="Refresh access token",
)
async def refresh(
    request: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db_session),
) -> TokenResponse:
    """
    Generate a new access token from a valid refresh token.
    """

    user_repository = UserRepository(db)

    refresh_token_repository = RefreshTokenRepository(db)

    service = AuthService(
        user_repository=user_repository,
        refresh_token_repository=refresh_token_repository,
    )

    return await service.refresh_access_token(request)

@router.post(
    "/logout",
    status_code=204,
    summary="Logout current session",
)
async def logout(
    request: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db_session),
) -> None:
    """
    Revoke the provided refresh token.
    """

    user_repository = UserRepository(db)

    refresh_token_repository = RefreshTokenRepository(db)

    service = AuthService(
        user_repository=user_repository,
        refresh_token_repository=refresh_token_repository,
    )

    await service.logout(request)