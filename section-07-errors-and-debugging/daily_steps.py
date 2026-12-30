def minutes_for(day):
    rest = day * 37 % 50
    if rest == 0:
        return 0
    return 600 / rest


total = 0
for day in range(1, 101):
    total += minutes_for(day)

print(round(total))
