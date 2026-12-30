from enum import Enum


class Light(Enum):
    RED = 60
    GREEN = 45
    YELLOW = 5


def next_light(light):
    if light == Light.RED:
        return Light.GREEN
    if light == Light.GREEN:
        return Light.YELLOW
    return Light.RED


light = Light.RED
for _ in range(4):
    print(light.name, light.value, "seconds")
    light = next_light(light)
