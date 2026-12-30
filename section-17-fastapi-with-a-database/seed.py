import random
from decimal import Decimal

from sqlalchemy import delete
from sqlmodel import Session

from db import engine
from models import Grower, Plant

random.seed(7)

colors = [
    "Red", "Blue", "White", "Pink", "Yellow",
    "Orange", "Purple", "Green", "Silver", "Golden",
]
plants = ["Rose", "Orchid", "Lily", "Fern", "Cactus", "Tulip"]

with Session(engine) as session:
    session.execute(delete(Plant))
    session.execute(delete(Grower))

    growers = [
        Grower(name="Oliver Green", city="London"),
        Grower(name="Amelia Brooks", city="York"),
        Grower(name="Thomas Reed", city="Bath"),
    ]
    session.add_all(growers)

    for color in colors:
        for plant in plants:
            session.add(Plant(
                name=f"{color} {plant}",
                price=Decimal(random.randint(300, 8000)) / 100,
                stock=random.randint(0, 30),
                grower=random.choice(growers),
            ))

    session.commit()
