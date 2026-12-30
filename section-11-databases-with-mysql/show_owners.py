from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT id, name, phone FROM owners")
for owner in cursor:
    print(owner)
connection.close()
