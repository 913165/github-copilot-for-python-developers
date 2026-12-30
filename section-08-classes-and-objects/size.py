from enum import Enum

class Size(Enum):
    SMALL = "S"
    LARGE = "L"

shirt = Size("S")
print(shirt.name)
