prices = [20, 35, 50, 8]

half_prices = []
for price in prices:
    half_prices.append(price / 2)
print(half_prices)

half_prices = [price / 2 for price in prices]
print(half_prices)

prices_above_10 = [price for price in prices if price > 10]
print(prices_above_10)
