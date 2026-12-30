from db import connect

connection = connect()
cursor = connection.cursor()
cursor.execute("""
    SELECT customers.name, rentals.start_date FROM customers
    LEFT JOIN rentals ON rentals.customer_id = customers.id
""")
for name, start in cursor:
    print(name, start)
connection.close()
