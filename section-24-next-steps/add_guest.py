def add_guest(name: str, guests: list[str] | None = None) -> list[str]:
    if guests is None:
        guests = []
    guests.append(name)
    return guests


print(add_guest("Emma"))
print(add_guest("Noah"))
