class House:
    def __init__(self, rooms):
        self.rooms = rooms

class Hotel(House):
    def __init__(self, rooms, stars):
        super().__init__(rooms)
        self.stars = stars

hotel = Hotel(80, 4)
print(hotel.rooms, "rooms")
