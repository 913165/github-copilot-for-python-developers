import csv

total = 0
with open("orders.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + float(row["price"])
print(total)
