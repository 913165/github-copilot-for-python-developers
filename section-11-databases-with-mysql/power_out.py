from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("UPDATE customers SET credit = credit - 20 WHERE id = 1")
print("20 taken from Emma")
raise SystemExit("The power goes out!")
cursor.execute("UPDATE customers SET credit = credit + 20 WHERE id = 2")
connection.commit()
