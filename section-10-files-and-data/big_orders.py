import csv

saved = 0

with open("orders.csv", newline="", encoding="utf-8") as input_file:
    reader = csv.DictReader(input_file)
    with open("big_orders.csv", "w", newline="", encoding="utf-8") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames)
        writer.writeheader()
        for order in reader:
            if int(order["count"]) * float(order["price"]) >= 100:
                writer.writerow(order)
                saved += 1

print(f"Saved {saved} orders.")
