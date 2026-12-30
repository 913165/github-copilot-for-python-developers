from datetime import UTC, datetime

from sqlmodel import Field, SQLModel


class OrderCreate(SQLModel):
    name: str
    dish: str


class LunchOrder(OrderCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)
    created: datetime = Field(
        default_factory=lambda: datetime.now(UTC)
    )
