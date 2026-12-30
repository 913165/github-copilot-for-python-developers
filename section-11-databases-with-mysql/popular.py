from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("""
    SELECT bike_id, COUNT(*) FROM rentals
    GROUP BY bike_id HAVING COUNT(*) > 1
""")
print(cursor.fetchall())
connection.close()
