import json
from datetime import date

from read_sales import read_sales


def make_report(good_rows):
    total = 0
    product_totals = {}
    day_totals = {}

    for date, product, count, price in good_rows:
        sale_total = count * price
        total += sale_total
        product_totals[product] = product_totals.get(product, 0) + sale_total
        day_totals[date] = day_totals.get(date, 0) + sale_total

    product_totals = dict(
        sorted(product_totals.items(), key=lambda item: item[1], reverse=True)
    )
    best_day = max(day_totals, key=day_totals.get) if day_totals else None

    return {
        "total": round(total, 2),
        "number_of_sales": len(good_rows),
        "product_totals": {
            product: round(amount, 2)
            for product, amount in product_totals.items()
        },
        "best_day": best_day,
    }


if __name__ == "__main__":
    good_rows, bad_rows = read_sales("sales.csv")
    report = make_report(good_rows)

    with open("report.json", "w") as file:
        json.dump(report, file, indent=2)

    today = date.today()
    print(f"Sales report, {today.day} {today.strftime('%B %Y')}")
    print(f"Total: ${report['total']:.2f}")
    print(f"Number of sales: {report['number_of_sales']}")
    print("Product totals:")
    for product, amount in report["product_totals"].items():
        print(f"  {product}: ${amount:.2f}")
    print(f"Best day: {report['best_day']}")
    print("Bad rows:")
    for line_number, row in bad_rows:
        print(f"  Line {line_number}: {row}")
