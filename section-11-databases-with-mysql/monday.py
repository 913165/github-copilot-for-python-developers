from db import connect
from repair_shop import bring

connection = connect()
bring(connection, "Olivia", "555 0101", "City Star", "loose bell")

cursor = connection.cursor()
cursor.execute("SELECT id, name, phone FROM owners")
for owner in cursor:
    print(owner)
connection.close()
