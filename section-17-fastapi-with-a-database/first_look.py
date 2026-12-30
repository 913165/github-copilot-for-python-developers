from sqlmodel import Field, Session, SQLModel, create_engine, select


class Plant(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: float


engine = create_engine("sqlite:///:memory:")
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    session.add_all([
        Plant(name="Fern", price=12.50),
        Plant(name="Cactus", price=6),
        Plant(name="Orchid", price=24),
    ])
    session.commit()

    statement = select(Plant).where(Plant.price < 15).order_by(Plant.price)
    for plant in session.exec(statement):
        print(plant)
