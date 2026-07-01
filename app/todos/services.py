from sqlalchemy.ext.asyncio import AsyncSession

from app.users.interfaces import UserServiceABC

from .interfaces import TodoRepoABC, TodoServiceABC
from .models import Todo


class TodoService(TodoServiceABC):
   

    todo_repo: TodoRepoABC
    user_service: UserServiceABC 

    async def create_todo(self, session: AsyncSession, title: str, user_id: int) -> Todo:

        await self.user_service.get_user(session, user_id)
        return await self.todo_repo.create_todo(session, title=title, user_id=user_id)
