import asyncio
import sys
import pathlib


PROJECT_ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from sqlalchemy.ext.asyncio import create_async_engine
from web_fractal.db import Base

from app import config
from app.archtool_conf.bundle_project import bundle


async def create_tables():
    from app.users.models import User  
    from app.todos.models import Todo  

    engine = create_async_engine(config.DATABASE_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    await engine.dispose()


def main():
    import uvicorn


    asyncio.run(create_tables())


    _, app = bundle()

    uvicorn.run(app, host=config.HOST, port=config.PORT)


if __name__ == "__main__":
    main()
