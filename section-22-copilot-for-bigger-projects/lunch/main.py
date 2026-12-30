import logging
from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta
from time import perf_counter
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request, Response
from sqlmodel import Session, SQLModel, select

from lunch.db import engine, get_session
from lunch.log import setup_logging
from lunch.models import LunchOrder, OrderCreate
from lunch.settings import settings

setup_logging()
logger = logging.getLogger("lunch")


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)


@app.middleware("http")
async def log_request(request: Request, call_next):
    start = perf_counter()
    status = 500
    try:
        response = await call_next(request)
        status = response.status_code
        return response
    except Exception:
        logger.exception("%s %s failed", request.method, request.url.path)
        raise
    finally:
        elapsed_ms = (perf_counter() - start) * 1000
        logger.info(
            "%s %s %s %.2f ms",
            request.method,
            request.url.path,
            status,
            elapsed_ms,
        )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/orders", response_model=LunchOrder)
def create_order(
    order: OrderCreate,
    session: Annotated[Session, Depends(get_session)],
):
    db_order = LunchOrder.model_validate(order)
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    logger.info("Order %s: %s", db_order.id, db_order.dish)
    return db_order


@app.get("/orders", response_model=list[LunchOrder])
def get_orders(session: Annotated[Session, Depends(get_session)]):
    return session.exec(select(LunchOrder)).all()


@app.get("/orders/today")
def orders_today(
    session: Annotated[Session, Depends(get_session)],
) -> list[LunchOrder]:
    start = datetime.now(UTC).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    end = start + timedelta(days=1)

    orders = session.exec(
        select(LunchOrder)
        .where(LunchOrder.created >= start, LunchOrder.created < end)
        .order_by(LunchOrder.dish)
    ).all()

    logger.info("Found %s orders for today", len(orders))
    return list(orders)


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(
    order_id: int,
    session: Annotated[Session, Depends(get_session)],
) -> Response:
    order = session.get(LunchOrder, order_id)

    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")

    session.delete(order)
    session.commit()

    logger.info("Deleted order %s", order_id)
    return Response(status_code=204)


@app.get("/report")
def report(session: Annotated[Session, Depends(get_session)]):
    orders = session.exec(select(LunchOrder)).all()
    dishes = {order.dish for order in orders}
    return {"orders_per_dish": len(orders) / len(dishes) if dishes else 0}
