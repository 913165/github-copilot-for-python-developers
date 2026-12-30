from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT * FROM bikes WHERE name = %s", ("City Star",))
print(cursor.fetchone())
connection.close()
