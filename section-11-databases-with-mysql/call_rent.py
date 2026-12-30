import mysql.connector
from db import connect

connection = connect()
cursor = connection.cursor()

try:
    cursor.callproc("rent_bike", (1, 2, 3))
    connection.commit()
    print("The bike is yours.")
except mysql.connector.Error as error:
    connection.rollback()
    print(error.msg)
finally:
    cursor.close()
    connection.close()
