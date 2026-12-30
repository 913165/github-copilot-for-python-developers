from enum import Enum

class Door(Enum):
    OPEN = "open"
    CLOSED = "closed"

door = Door.OPEN
print(door == Door.OPEN)
