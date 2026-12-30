class Duration:
    def __init__(self, minutes):
        self.minutes = minutes

    def __str__(self):
        return f"{self.minutes // 60} h {self.minutes % 60} min"

    def __add__(self, other):
        return Duration(self.minutes + other.minutes)

    def __eq__(self, other):
        return self.minutes == other.minutes

    def __lt__(self, other):
        return self.minutes < other.minutes


film = Duration(90)
dinner = Duration(45)

print(film + dinner)
print(dinner < film)
print(film == Duration(90))
print(max(film, dinner))
