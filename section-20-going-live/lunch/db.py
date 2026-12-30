from sqlalchemy.engine import make_url
from sqlmodel import Session, create_engine

from lunch.settings import settings

connect_args = {}
if make_url(settings.database_url).get_backend_name() == "sqlite":
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.database_url, connect_args=connect_args)


def get_session():
    with Session(engine) as session:
        yield session
