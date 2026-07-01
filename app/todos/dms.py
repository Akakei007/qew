from web_fractal.dtos import Base


class TodoDM(Base):
    id: int
    title: str
    is_completed: bool
    user_id: int
