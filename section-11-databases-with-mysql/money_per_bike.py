from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("""
    SELECT bikes.name, COUNT(rentals.id),
           COALESCE(SUM(bikes.price * rentals.days), 0) AS money
    FROM bikes
    LEFT JOIN rentals ON rentals.bike_id = bikes.id
    GROUP BY bikes.id, bikes.name
    ORDER BY money DESC
""")

for name, count, money in cursor:
    print(f"{name}: {count} rentals, {money:.2f} earned")

cursor.close()
connection.close()
