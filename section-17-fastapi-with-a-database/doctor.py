import socket
from pathlib import Path

import mysql.connector
from dotenv import dotenv_values
from mysql.connector import errorcode


def main():
    if not Path(".env").is_file():
        print("Create a .env file with DB_USER and DB_PASSWORD.")
        return

    settings = dotenv_values(".env")
    if not settings.get("DB_USER") or not settings.get("DB_PASSWORD"):
        print("Set DB_USER and DB_PASSWORD in .env.")
        return
    print(".env: ok")

    try:
        with socket.create_connection(("localhost", 3306), timeout=3):
            pass
    except OSError:
        print("Start MySQL and check that it listens on localhost:3306.")
        return
    print("MySQL server: ok")

    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            user=settings["DB_USER"],
            password=settings["DB_PASSWORD"],
        )
    except mysql.connector.Error as error:
        print(f"Login failed: {error}. Check your credentials and MySQL access.")
        return
    print("Login: ok")

    try:
        connection.database = "plant_shop"
        print("Database plant_shop: ok")
    except mysql.connector.Error as error:
        if error.errno == errorcode.ER_BAD_DB_ERROR:
            print("Create the plant_shop database.")
        else:
            print(f"Cannot use plant_shop: {error}. Check database access.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
