from typing import Annotated

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlmodel import Session

from db import get_session

app = FastAPI(title="Plant Shop")


@app.get("/health")
def health(session: Annotated[Session, Depends(get_session)]):
    session.exec(text("SELECT 1"))
    return {"database": "ok"}
