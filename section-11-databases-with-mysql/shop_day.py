from decimal import Decimal
from db import connect
from repair_shop import bring, finish, waiting

connection = connect()

try:
    first = bring(connection, "Olivia", "555-0101", "City Star", "flat tire")
    bring(connection, "Jack", "555-0102", "Mountain Fox", "broken brakes")
    bring(connection, "Olivia", "555-0101", "Little Racer", "loose chain")

    finish(connection, first, Decimal("15.00"))

    for repair_id, name, bike, problem, brought in waiting(connection):
        print(f"{repair_id}: {name} - {bike}, {problem}, brought {brought}")
finally:
    connection.close()
