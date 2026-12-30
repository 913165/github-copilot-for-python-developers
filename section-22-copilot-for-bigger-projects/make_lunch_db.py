from datetime import UTC, datetime, timedelta

from sqlmodel import Session, SQLModel, select

from lunch.db import engine
from lunch.models import LunchOrder

SQLModel.metadata.create_all(engine)

today = datetime.now(UTC)
yesterday = today - timedelta(days=1)

orders = [
    LunchOrder(name="Emma", dish="Tomato soup", created=yesterday),
    LunchOrder(name="Noah", dish="Cheese sandwich", created=yesterday),
    LunchOrder(name="Olivia", dish="Tomato soup", created=today),
    LunchOrder(name="Liam", dish="Green salad", created=today),
    LunchOrder(name="Emma", dish="Tomato soup", created=today),
]

with Session(engine) as session:
    if session.exec(select(LunchOrder)).first() is None:
        session.add_all(orders)
        session.commit()
    print(len(session.exec(select(LunchOrder)).all()), "orders in lunch.db")
