from db import connect

connection = connect()
cursor = connection.cursor()

bikes = [
    ("City Star", 12.50),
    ("Mountain Fox", 18.00),
    ("Little Racer", 9.90)
]

cursor.executemany(
    "INSERT INTO bikes (name, price) VALUES (%s, %s)",
    bikes
)
connection.commit()

print(f"Added {cursor.rowcount} bikes.")
cursor.close()
connection.close()
