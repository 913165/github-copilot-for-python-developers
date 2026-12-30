from db import connect

connection = connect()
cursor = connection.cursor(dictionary=True)

cursor.execute(
    "SELECT name, price FROM bikes WHERE free = TRUE ORDER BY price"
)

for bike in cursor.fetchall():
    print(f"{bike['name']}: {bike['price']:.2f} per day")

cursor.close()
connection.close()
