from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("INSERT INTO bikes (name, price) VALUES ('Night Rider', 22.00)")
connection.commit()
print("Added.")
cursor.close()
connection.close()
