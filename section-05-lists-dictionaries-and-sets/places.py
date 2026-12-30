places = [
    ("London", 51.5, -0.1),
    ("Cairo", 30.0, 31.2),
    ("Sydney", -33.9, 151.2)
]

for name, latitude, longitude in places:
    if latitude > 0:
        print(name, "is in the north")
    else:
        print(name, "is in the south")
