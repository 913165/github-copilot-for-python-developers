numbers = [3, 1, 3, 2]
numbers_tuple = tuple(numbers)
unique_sorted_numbers = sorted(set(numbers))

print(numbers_tuple)
print(unique_sorted_numbers)

names = ["Emma", "Jack"]
ages = [30, 25]
people = dict(zip(names, ages))

print(people)
print(list(people.keys()))
print(list(people.values()))
