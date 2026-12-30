import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def connect():
    return mysql.connector.connect(
        host="localhost",
        database="bike_rental",
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
