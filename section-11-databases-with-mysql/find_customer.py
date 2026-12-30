from db import connect

name = input("Your name: ")
connection = connect()
cursor = connection.cursor()
query = "SELECT name, city FROM customers WHERE name = %s"
cursor.execute(query, (name,))

for customer in cursor:
    print(customer[0], customer[1])

cursor.close()
connection.close()
