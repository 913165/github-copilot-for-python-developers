class Heating:
    def __init__(self):
        self._temperature = 20

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if value < 5 or value > 30:
            raise ValueError("Only 5 to 30 degrees")
        self._temperature = value


heating = Heating()
heating.temperature = 23
print(heating.temperature)

try:
    heating.temperature = 300
except ValueError as error:
    print(error)

print(heating.temperature)
