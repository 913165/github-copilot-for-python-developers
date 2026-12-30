from db import connect

connection = connect()
cursor = connection.cursor()
column = "price"
allowed_columns = ["name", "price", "free"]

if column in allowed_columns:
    cursor.execute(f"SELECT name, price FROM bikes ORDER BY {column}")
    for bike in cursor:
        print(bike[0], bike[1])
else:
    print("Invalid sorting column.")
connection.close()
