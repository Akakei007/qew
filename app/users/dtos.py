from web_fractal.dtos import Base


class CreateUserDTO(Base):
    email: str
    name: str
