from dataclasses import dataclass

@dataclass
class Seat:
    row: int
    number: int = 1

print(Seat(4, 12))
