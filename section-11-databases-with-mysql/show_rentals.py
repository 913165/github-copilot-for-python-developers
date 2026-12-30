from db import connect

connection = connect()
cursor = connection.cursor(dictionary=True)
cursor.execute("""
    SELECT rentals.start_date, customers.name AS customer,
           bikes.name AS bike, rentals.days
    FROM rentals
    JOIN customers ON rentals.customer_id = customers.id
    JOIN bikes ON rentals.bike_id = bikes.id
    ORDER BY rentals.start_date
""")

for rental in cursor:
    print(f"{rental['start_date']}: {rental['customer']} rented "
          f"{rental['bike']} for {rental['days']} days.")

cursor.close()
connection.close()
