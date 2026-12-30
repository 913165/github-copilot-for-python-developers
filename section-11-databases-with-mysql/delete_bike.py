from db import connect

name = input("Which bike should go? ")
connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT id, name, price FROM bikes WHERE name = %s LIMIT 1", (name,))
bike = cursor.fetchone()

if bike is None:
    print("No bike with that name was found.")
else:
    print(f"{bike[1]}: {bike[2]}")
    answer = input("Really delete it? yes or no: ")
    if answer.strip().lower() == "yes":
        cursor.execute("DELETE FROM bikes WHERE id = %s", (bike[0],))
        connection.commit()
        print("Bike deleted.")

cursor.close()
connection.close()
