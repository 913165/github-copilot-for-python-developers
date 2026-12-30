from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("UPDATE bikes SET price = 9.99 WHERE name = 'Night Rider'")
print("Changed:", cursor.rowcount)
connection.commit()

cursor.execute("SELECT name, price FROM bikes")
for bike in cursor:
    print(bike[0], bike[1])
connection.close()
