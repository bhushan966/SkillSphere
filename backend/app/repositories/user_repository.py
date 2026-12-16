"""
User repository.

Provides database operations for the User model.
"""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    """
    Repository for user database operations.
    """

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        user: User,
    ) -> User:
        """
        Persist a new user.
    """

        self.session.add(user)

        await self.session.flush()

        await self.session.refresh(user)

        return user

    async def get_by_id(
        self,
        user_id: UUID,
    ) -> User | None:
        """
        Retrieve a user by ID.
        """

        statement = (
            select(User)
            .where(User.id == user_id)
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def get_by_email(
        self,
        email: str,
    ) -> User | None:
        """
        Retrieve a user by email.
        """

        statement = (
            select(User)
            .where(User.email == email)
        )

        result = await self.session.execute(statement)

        return result.scalar_one_or_none()

    async def exists_by_email(
        self,
        email: str,
    ) -> bool:
        """
        Check whether a user already exists.
        """

        user = await self.get_by_email(email)

        return user is not None

    async def update(
        self,
        user: User,
    ) -> User:
        """
        Persist changes to an existing user.
        """

        await self.session.flush()

        await self.session.refresh(user)

        return user