from db import connect

connection = connect()
cursor = connection.cursor()
name = "Emma"
cursor.execute("SELECT * FROM customers WHERE name = %s", (name,))
print(cursor.fetchall())
connection.close()
