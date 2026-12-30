prices = [12, 8, 15]
voucher = 5

total = 0
for price in prices:
    total = total + price
total = total - voucher

print("Total:", total)
