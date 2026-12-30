import statistics

grades = {"Emma": [2, 1, 3], "Jack": []}

for name, numbers in grades.items():
    if numbers:
        print(name, statistics.mean(numbers))
    else:
        print(name, "has no grades yet")
