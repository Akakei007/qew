from web_fractal.dtos import Base


class CreateTodoDTO(Base):
    title: str
    user_id: int
