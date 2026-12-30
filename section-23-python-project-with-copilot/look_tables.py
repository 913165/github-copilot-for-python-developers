from sqlalchemy import inspect

from shed.db import engine, make_tables

make_tables()
print(inspect(engine).get_table_names())
