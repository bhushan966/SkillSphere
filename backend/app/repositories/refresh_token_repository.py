"""
Refresh token repository.

Provides database operations for refresh tokens.
"""

from datetime import datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.refresh_token import RefreshToken
from datetime import timezone


class RefreshTokenRepository:
    """
    Repository for refresh-token database operations.
    """

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        refresh_token: RefreshToken,
    ) -> RefreshToken:
        """
        Persist a new refresh token.
        """

        self.session.add(refresh_token)

        await self.session.flush()

        await self.session.refresh(refresh_token)

        return refresh_token

    async def get_by_token_hash(
        self,
        token_hash: str,
    ) -> RefreshToken | None:
        """
        Retrieve a refresh token by its hash.
        """

        statement = (
            select(RefreshToken)
            .where(
                RefreshToken.token_hash == token_hash,
            )
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def get_by_id(
        self,
        token_id: UUID,
    ) -> RefreshToken | None:
        """
        Retrieve a refresh token by ID.
        """

        statement = (
            select(RefreshToken)
            .where(
                RefreshToken.id == token_id,
            )
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def revoke(
        self,
        refresh_token: RefreshToken,
    ) -> RefreshToken:
        """
        Revoke a refresh token.
        """

        refresh_token.is_revoked = True
        refresh_token.revoked_at = datetime.now(timezone.utc)

        await self.session.flush()

        await self.session.refresh(refresh_token)

        return refresh_token

    async def revoke_all_for_user(
        self,
        user_id: UUID,
    ) -> None:
        """
        Revoke all refresh tokens belonging to a user.
        """

        statement = (
            select(RefreshToken)
            .where(
                RefreshToken.user_id == user_id,
                RefreshToken.is_revoked.is_(False),
            )
        )

        result = await self.session.execute(statement)

        tokens = result.scalars().all()

        now = datetime.now(timezone.utc)

        for token in tokens:
            token.is_revoked = True
            token.revoked_at = now

        await self.session.flush()

    async def delete_expired(
        self,
        current_time: datetime,
    ) -> int:
        """
        Delete expired refresh tokens.

        Returns:
            Number of deleted tokens.
        """

        statement = (
            select(RefreshToken)
            .where(
                RefreshToken.expires_at < current_time,
            )
        )

        result = await self.session.execute(statement)

        tokens = result.scalars().all()

        for token in tokens:
            await self.session.delete(token)

        await self.session.flush()

        return len(tokens)