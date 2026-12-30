from decimal import Decimal

from sqlmodel import Field, Relationship, SQLModel


class GrowerBase(SQLModel):
    name: str = Field(min_length=2, max_length=60, unique=True)
    city: str = Field(min_length=2, max_length=60)


class Grower(GrowerBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    plants: list["Plant"] = Relationship(back_populates="grower")


class PlantBase(SQLModel):
    name: str = Field(min_length=2, max_length=60, unique=True)
    price: Decimal = Field(gt=0, max_digits=8, decimal_places=2)
    stock: int = Field(default=0, ge=0)
    sunny: bool = False
    grower_id: int = Field(foreign_key="grower.id")


class Plant(PlantBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    grower: Grower = Relationship(back_populates="plants")


class PlantChange(SQLModel):
    name: str | None = Field(default=None, min_length=2, max_length=60)
    price: Decimal | None = Field(default=None, gt=0, max_digits=8, decimal_places=2)
    stock: int | None = Field(default=None, ge=0)
    grower_id: int | None = None


class GrowerWithPlants(GrowerBase):
    id: int
    plants: list[Plant]
