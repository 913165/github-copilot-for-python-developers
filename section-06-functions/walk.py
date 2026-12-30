def walk_time(distance: float, speed: float = 5.0) -> int:
    return round(distance / speed * 60)


def describe(minutes: int) -> str:
    return f"{minutes} minutes"


print(describe(walk_time(3.0)))
