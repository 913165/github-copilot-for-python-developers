from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("SELECT VERSION()")
version = cursor.fetchone()[0]
print(f"MySQL version {version}")
cursor.close()
connection.close()
