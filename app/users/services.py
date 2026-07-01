from sqlalchemy.ext.asyncio import AsyncSession

from .interfaces import UserRepoABC, UserServiceABC
from .models import User


class UserService(UserServiceABC):
    """Сервис User."""

    user_repo: UserRepoABC

    async def get_user(self, session: AsyncSession, user_id: int) -> User:
        return await self.user_repo.get_user(session, user_id)
