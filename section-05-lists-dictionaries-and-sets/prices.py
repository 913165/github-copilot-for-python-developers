prices = {"apple": 0.50, "banana": 0.30, "mango": 1.80}

print(f"{prices['mango']:.2f}")

prices["kiwi"] = 0.40
prices["banana"] = 0.35
del prices["apple"]

for fruit, price in prices.items():
    print(f"{fruit}: {price:.2f}")

fruit = input("Enter a fruit: ").strip().lower()
if fruit in prices:
    print(f"{prices[fruit]:.2f}")
else:
    print("We do not have this.")
