class Trip:
    def __init__(self, km, hours):
        self.km = km
        self.hours = hours

    @property
    def speed(self):
        return self.km / self.hours

trip = Trip(120, 2)
print(trip.speed)
