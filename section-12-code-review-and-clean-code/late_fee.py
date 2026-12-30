def late_fee(days, member):
    fee = max(0, days - 7) * 0.5
    if member:
        fee = fee / 2
    if fee > 10:
        fee = 10
    return fee


print(late_fee(5, False))
print(late_fee(10, False))
print(late_fee(10, True))
