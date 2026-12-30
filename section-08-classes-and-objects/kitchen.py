class Oven:
    def heat(self):
        print("180 degrees")

class Kitchen:
    def __init__(self):
        self.oven = Oven()

kitchen = Kitchen()
kitchen.oven.heat()
print("Is it an oven?", isinstance(kitchen, Oven))
