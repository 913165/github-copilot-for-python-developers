from prices import PRICES, discount, total


def receipt(items):
    for item in items:
        print(f"{item}: {PRICES[item]}")
    print(f"Total: {discount(total(items))}")


receipt(["tea", "coffee", "cake"])
