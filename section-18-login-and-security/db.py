import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL
from sqlmodel import Session, create_engine

load_dotenv()

url = URL.create(
    "mysql+mysqlconnector",
    username=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host="localhost",
    database="plant_shop",
)

engine = create_engine(url, pool_pre_ping=True, isolation_level="READ COMMITTED")


def get_session():
    with Session(engine) as session:
        yield session
