from abc import abstractmethod

from archtool.layers.default_layer_interfaces import ABCController, ABCRepo, ABCService
from web_fractal.http.interfaces import HttpControllerABC
from sqlalchemy.ext.asyncio import AsyncSession

from .dtos import CreateTodoDTO
from .dms import TodoDM



class TodoRepoABC(ABCRepo):
    """Доступ к данным Todo."""

    @abstractmethod
    async def create_todo(self, session: AsyncSession, title: str, user_id: int) -> "Todo":
        """Создаёт задачу."""
        ...

    @abstractmethod
    async def get_todo(self, session: AsyncSession, todo_id: int) -> "Todo":
        """
        Возвращает задачу по ID.
        Бросает TodoNotFound, если не найдена.
        """
        ...

    @abstractmethod
    async def get_todos_by_user(self, session: AsyncSession, user_id: int) -> list["Todo"]:
        """Возвращает все задачи пользователя."""
        ...



class TodoServiceABC(ABCService):
    """Бизнес-логика домена Todo."""

    @abstractmethod
    async def create_todo(self, session: AsyncSession, title: str, user_id: int) -> "Todo":
        """
        Создаёт задачу с проверкой существования пользователя.
        Бросает UserNotFound, если пользователь не найден.
        """
        ...




class TodoControllerABC(ABCController, HttpControllerABC):
    """HTTP API для Todo."""

    @abstractmethod
    async def create_todo(self, payload: CreateTodoDTO) -> TodoDM: ...

    @abstractmethod
    async def list_todos(self, user_id: int) -> list[TodoDM]: ...

    @abstractmethod
    async def complete_todo(self, todo_id: int) -> TodoDM: ...
