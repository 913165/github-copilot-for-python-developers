from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from db import get_session
from models import Plant, PlantBase, PlantChange

router = APIRouter(prefix="/plants", tags=["plants"])

SessionDep = Annotated[Session, Depends(get_session)]


def find_plant(plant_id: int, session: SessionDep):
    plant = session.get(Plant, plant_id)
    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")
    return plant


PlantDep = Annotated[Plant, Depends(find_plant)]


def save_plant(session: Session, plant: Plant):
    with session.no_autoflush:
        statement = select(Plant.id).where(Plant.name == plant.name)
        if plant.id is not None:
            statement = statement.where(Plant.id != plant.id)
        if session.exec(statement).first() is not None:
            session.rollback()
            raise HTTPException(status_code=409, detail="Plant name already exists")

    session.add(plant)
    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        if getattr(error.orig, "errno", None) == 1452:
            raise HTTPException(status_code=404, detail="Grower not found") from error
        raise
    session.refresh(plant)
    return plant


@router.post("", status_code=201)
def create_plant(data: PlantBase, session: SessionDep):
    return save_plant(session, Plant.model_validate(data))


@router.get("")
def list_plants(
    session: SessionDep,
    search: Annotated[str | None, Query()] = None,
    sort: Annotated[Literal["name", "price"], Query()] = "name",
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
):
    statement = select(Plant)
    count = select(func.count()).select_from(Plant)
    if search:
        condition = Plant.name.contains(search, autoescape=True)
        statement = statement.where(condition)
        count = count.where(condition)

    total = session.exec(count).one()
    order = Plant.name if sort == "name" else Plant.price
    items = session.exec(statement.order_by(order, Plant.id).offset(offset).limit(limit)).all()
    return {"total": total, "items": items}


@router.get("/{plant_id}")
def get_plant(plant: PlantDep):
    return plant


@router.patch("/{plant_id}")
def update_plant(data: PlantChange, plant: PlantDep, session: SessionDep):
    changes = data.model_dump(exclude_unset=True)
    if any(value is None for value in changes.values()):
        raise HTTPException(status_code=422, detail="Fields cannot be null")
    plant.sqlmodel_update(changes)
    return save_plant(session, plant)


@router.delete("/{plant_id}", status_code=204)
def delete_plant(plant: PlantDep, session: SessionDep):
    session.delete(plant)
    session.commit()
    return Response(status_code=204)
