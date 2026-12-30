class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def describe(self):
        print(f"{self.name} drives {self.speed} km per hour.")


class Truck(Vehicle):
    def __init__(self, name, speed, load):
        super().__init__(name, speed)
        self.load = load

    def describe(self):
        super().describe()
        print(f"It carries {self.load} tons.")


bus = Vehicle("Bus", 80)
truck = Truck("Big Red", 90, 12)
bus.describe()
truck.describe()
