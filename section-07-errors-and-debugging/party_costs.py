def price_of(item):
    prices = {"cake": 25, "juice": 8, "balloons": 5}
    return prices[item]


def total_cost(items):
    total = 0
    for item in items:
        total += price_of(item)
    return total


def show_costs(name, items):
    print(f"{name} pays {total_cost(items)}")


show_costs("Emma", ["cake", "juice"])
show_costs("Jack", ["cake", "balloons"])
