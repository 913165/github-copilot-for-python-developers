from db import connect
from mysql.connector import Error

try:
    connection = connect()
    connection.close()
    print("Everything is fine.")
except Error as error:
    if error.errno == 1045:
        print("The MySQL username or password is incorrect.")
    elif error.errno == 1044:
        print("This user cannot access that database, or the database name is wrong.")
    elif error.errno == 2003:
        print("The MySQL server is not running or cannot be reached.")
    else:
        print(f"Database error {error.errno}: {error.msg}")
