class Garden:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    @property
    def area(self):
        return self.length * self.width

    @property
    def price(self):
        return self.area * 12


garden = Garden(8, 5)
print(garden.area)
print(garden.price)

garden.length = 10
print(garden.area)
print(garden.price)
