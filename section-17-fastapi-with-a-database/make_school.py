from sqlmodel import SQLModel

import bookings.models
from db import engine

SQLModel.metadata.create_all(engine)
print("The tables course and booking are ready.")
