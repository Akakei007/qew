from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .exceptions import TodoNotFound
from .interfaces import TodoRepoABC
from .models import Todo


class TodoRepo(TodoRepoABC):


    async def create_todo(self, session: AsyncSession, title: str, user_id: int) -> Todo:
        todo = Todo(title=title, user_id=user_id, is_completed=False)
        session.add(todo)
        await session.flush([todo])
        await session.refresh(todo)
        return todo

    async def get_todo(self, session: AsyncSession, todo_id: int) -> Todo:
        todo = await session.get(Todo, todo_id)
        if todo is None:
            raise TodoNotFound(todo_id)
        return todo

    async def get_todos_by_user(self, session: AsyncSession, user_id: int) -> list[Todo]:
        result = await session.execute(
            select(Todo).where(Todo.user_id == user_id)
        )
        return list(result.scalars().all())
