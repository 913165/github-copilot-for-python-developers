from math import sqrt


def area(width, height):
    return width * height


def is_big(room):
    if room["area"] is None:
        return False
    return room["area"] > 30


rooms = [
    {"name": "kitchen", "area": area(4, 3)},
    {"name": "living room", "area": area(6, 7)},
]
for room in rooms:
    print(room["name"], is_big(room), sqrt(room["area"]))
