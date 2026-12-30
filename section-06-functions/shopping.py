def add_prices(*prices):
    print(len(prices))
    return sum(prices)


print("Total:", add_prices(2.5, 4, 1.2))
print("Total:", add_prices(10, 5))
print("Total:", add_prices())
