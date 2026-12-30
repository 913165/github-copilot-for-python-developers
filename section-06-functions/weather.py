def check_week(temperatures):
    return min(temperatures), max(temperatures), sum(temperatures) / len(temperatures)


def is_warm(temperature):
    return temperature > 20


lowest, highest, average = check_week([18, 25, 21, 30, 19])

print(f"Lowest: {lowest}")
print(f"Highest: {highest}")
print(f"Average: {average}")

if is_warm(average):
    print("Warm week")
else:
    print("Cold week")
