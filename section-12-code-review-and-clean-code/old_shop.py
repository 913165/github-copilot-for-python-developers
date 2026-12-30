DISCOUNT_FACTORS = {
    "B": 0.5,
    "S": 0.8,
}


def total_per_customer(records):
    totals = {}
    for record in records:
        parts = record.split(";")
        customer = parts[0]
        price = float(parts[1]) * DISCOUNT_FACTORS.get(parts[2], 1)
        if customer in totals:
            totals[customer] = totals[customer] + price
        else:
            totals[customer] = price
    return totals


def best_customer(totals):
    highest_total = 0
    best_name = ""
    for customer in totals:
        if totals[customer] > highest_total:
            highest_total = totals[customer]
            best_name = customer
    return best_name


def make_report(records):
    totals = total_per_customer(records)
    report = ""
    for customer in totals:
        report = report + customer + " " + str(round(totals[customer], 2)) + "\n"
    report = report + "best " + best_customer(totals)
    return report


print(make_report(["Emma;20;N", "Jack;30;B", "Emma;10;S", "Lily;45.5;N"]))
