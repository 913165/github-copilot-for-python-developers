def bake(minutes):
    print("Oven on")
    try:
        number = int(minutes)
        print("Bread is ready after", number, "minutes")
    finally:
        print("Oven off")

bake("forty")
