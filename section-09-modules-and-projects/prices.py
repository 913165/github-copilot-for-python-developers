PRICES = {"tea": 3, "coffee": 4, "cake": 5}


def total(items):
    return sum(PRICES[item] for item in items)


def discount(amount):
    if amount >= 10:
        return amount * 0.9
    return amount
