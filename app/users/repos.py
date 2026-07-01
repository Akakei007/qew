from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

from .exceptions import UserNotFound, UserConflictError
from .interfaces import UserRepoABC
from .models import User


class UserRepo(UserRepoABC):
    """Репозиторий User. Без __init__, без полей-зависимостей."""

    async def create_user(self, session: AsyncSession, email: str, name: str) -> User:
        user = User(email=email, name=name)
        session.add(user)
        try:
            await session.flush([user])
            await session.refresh(user)
        except IntegrityError:
            await session.rollback()
            raise UserConflictError("email", email)
        return user

    async def get_user(self, session: AsyncSession, user_id: int) -> User:
        user = await session.get(User, user_id)
        if user is None:
            raise UserNotFound(user_id)
        return user
