from abc import abstractmethod

from archtool.layers.default_layer_interfaces import ABCController, ABCRepo, ABCService
from web_fractal.http.interfaces import HttpControllerABC
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateUserDTO
from .dms import UserDM



class UserRepoABC(ABCRepo):
    """Доступ к данным User."""

    @abstractmethod
    async def create_user(self, session: AsyncSession, email: str, name: str) -> "User":
        """
        Создаёт пользователя.
        Бросает UserConflictError, если email уже занят.
        """
        ...

    @abstractmethod
    async def get_user(self, session: AsyncSession, user_id: int) -> "User":
        """
        Возвращает пользователя по ID.
        Бросает UserNotFound, если не найден.
        """
        ...



class UserServiceABC(ABCService):
    """Бизнес-логика домена User."""

    @abstractmethod
    async def get_user(self, session: AsyncSession, user_id: int) -> "User":
        """
        Возвращает пользователя по ID.
        Бросает UserNotFound, если не найден.
        """
        ...

class UserControllerABC(ABCController, HttpControllerABC):
    """HTTP API для User."""

    @abstractmethod
    async def create_user(self, payload: CreateUserDTO) -> UserDM: ...

    @abstractmethod
    async def find_user(self, user_id: int) -> UserDM: ...
