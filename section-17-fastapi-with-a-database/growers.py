from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from db import get_session
from models import Grower, GrowerBase, GrowerWithPlants

router = APIRouter(prefix="/growers", tags=["growers"])

SessionDep = Annotated[Session, Depends(get_session)]


@router.post("", status_code=201)
def create_grower(data: GrowerBase, session: SessionDep):
    grower = Grower.model_validate(data)
    session.add(grower)
    session.commit()
    session.refresh(grower)
    return grower


@router.get("")
def list_growers(session: SessionDep):
    return session.exec(select(Grower)).all()


@router.get("/{grower_id}", response_model=GrowerWithPlants)
def get_grower(grower_id: int, session: SessionDep):
    grower = session.get(Grower, grower_id)
    if grower is None:
        raise HTTPException(status_code=404, detail="Grower not found")
    return grower
