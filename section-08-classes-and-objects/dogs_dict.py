bruno = {"name": "Bruno", "age": 4, "hungry": True}
bella = {"name": "Bella", "age": 2, "hungry": False}

def feed(dog):
    dog["hungry"] = False
    print(f"{dog['name']} eats")

def show(dog):
    print(f"{dog['name']}, {dog['age']} years, hungry: {dog['hungry']}")

show(bruno)
feed(bruno)
show(bruno)
show(bella)
