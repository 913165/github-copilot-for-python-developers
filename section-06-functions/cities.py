cities = [("Paris", 2.1), ("Oslo", 0.7), ("Rome", 2.8), ("Copenhagen", 0.6)]

print(sorted(cities, key=lambda city: city[1]))
print(sorted(cities, key=lambda city: city[1], reverse=True))
print(sorted(cities, key=lambda city: len(city[0])))

print(max(cities, key=lambda city: city[1])[0])
