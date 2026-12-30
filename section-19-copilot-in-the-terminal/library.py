import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()

with mysql.connector.connect(
    host="localhost",
    user=os.environ["LIBRARY_USER"],
    password=os.environ["LIBRARY_PASSWORD"],
    database="library",
) as connection:
    with connection.cursor() as cursor:
        cursor.execute("SELECT id, title, author, `year` FROM book")
        books = cursor.fetchall()

        for book in books:
            print(*book, sep=" | ")

        print(f"Total books: {len(books)}")
