import csv

total = 0

with open("orders.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for order in reader:
        count = int(order["count"])
        amount = count * float(order["price"])
        total += amount
        print(f'{order["customer"]}: {count} x {order["product"]} = {amount:.2f}')

print(f"Total: {total:.2f}")
