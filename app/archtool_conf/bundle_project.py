from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from archtool.dependency_injector import DependencyInjector
from archtool.global_types import AppModule

from web_fractal.building_utils import import_all_models
from web_fractal.http.interfaces import HttpControllerABC
from web_fractal.db import Base

from app import config
from app.archtool_conf.custom_layers import APPS, app_layers


def bundle() -> tuple[DependencyInjector, any]:
    """Собирает FastAPI-приложение с DI."""
    from fastapi import FastAPI

    app = FastAPI(title="ToDo API", version="1.0.0")


    injector = DependencyInjector(
        modules_list=APPS,
        layers=app_layers,
        project_root=_get_project_root(),
    )


    _init_deps(injector)

   
    import_all_models(Base=Base)

    
    injector.inject()

   
    _initialize_controllers(injector=injector, app=app)

    return injector, app


def _init_deps(injector: DependencyInjector) -> None:
    engine = create_async_engine(config.DATABASE_URL, echo=False)
    session_maker = async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    injector.register(key=async_sessionmaker, value=session_maker, inject_into=False)


def _initialize_controllers(injector, app) -> None:
    """Инициализирует HTTP-роуты всех контроллеров и подключает их к FastAPI."""
    from inspect import isclass
    for key, value in injector.dependencies.items():
        if isclass(type(value)) and isinstance(value, HttpControllerABC):
            value.init_http_routes()
            app.include_router(value.router)


def _get_project_root():
    import pathlib

    return pathlib.Path(__file__).parent.parent.parent
