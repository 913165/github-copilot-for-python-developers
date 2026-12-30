from sqlalchemy import inspect
from sqlmodel import SQLModel

import models
from db import engine

SQLModel.metadata.create_all(engine)

for name in inspect(engine).get_table_names():
    print(name)
