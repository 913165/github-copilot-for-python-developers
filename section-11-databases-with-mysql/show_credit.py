from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT name, credit FROM customers WHERE id IN (1, 2)")
for name, credit in cursor:
    print(name, credit)
connection.close()
