neighbors = [
    {"name": "Emma", "city": "Paris", "pets": 2},
    {"name": "Jack", "city": "Rome", "pets": 1},
    {"name": "Olivia", "city": "Oslo", "pets": 0},
]

for person in neighbors:
    if person["pets"] > 0:
        print(person["name"])
