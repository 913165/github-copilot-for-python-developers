from sqlmodel import SQLModel

import club.models
from db import engine

SQLModel.metadata.create_all(engine)
print("The table user is ready.")
