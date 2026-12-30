from collections.abc import Generator
from typing import Annotated, Any

from fastapi import Depends
from sqlalchemy.engine import Engine
from sqlmodel import Session, SQLModel, create_engine

import shed.models  # noqa: F401
from shed.settings import settings


def make_engine() -> Engine:
    kwargs: dict[str, Any] = {}

    if settings.database_url.startswith("sqlite"):
        kwargs["connect_args"] = {"check_same_thread": False}
    elif settings.database_url.startswith("mysql"):
        kwargs["isolation_level"] = "READ COMMITTED"

    return create_engine(settings.database_url, **kwargs)


engine = make_engine()


def make_tables() -> None:
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
