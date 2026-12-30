import os
from datetime import date

import mysql.connector
from dotenv import load_dotenv

load_dotenv()

book_id = int(input("Book ID: "))
reader = input("Reader name: ")

with mysql.connector.connect(
    host="localhost",
    user=os.environ["LIBRARY_USER"],
    password=os.environ["LIBRARY_PASSWORD"],
    database="library",
) as connection:
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO loan (book_id, reader, loan_date) "
            "SELECT id, %s, %s FROM book WHERE id = %s",
            (reader, date.today(), book_id),
        )

        if cursor.rowcount == 0:
            print("Sorry, that book does not exist.")
        else:
            connection.commit()
            print("Loan saved.")
