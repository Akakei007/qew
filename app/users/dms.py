from web_fractal.dtos import Base


class UserDM(Base):
    id: int
    email: str
    name: str
