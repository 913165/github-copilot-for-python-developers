def late_fee(days, member):
    if days > 7:
        fee = days * 0.5
    if member == "yes":
        fee = fee / 2
    if fee > 10:
        fee = 10
    return fee


print(late_fee(10, "no"))
print(late_fee(10, "yes"))
