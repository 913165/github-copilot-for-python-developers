import math
from datetime import date, timedelta

book = input("Book name: ")
pages = int(input("Number of pages: "))
per_day = int(input("Pages per day: "))

days = math.ceil(pages / per_day)
finish = date.today() + timedelta(days=days - 1)

print(f"You need {days} days to read {book}.")
print(f"You will finish on {finish}.")
