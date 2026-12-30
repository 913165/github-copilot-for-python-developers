phones: dict[str, str] = {
    "Emma": "555-0101",
    "Jack": "555-0102",
}


def find_phone(name: str) -> str | None:
    return phones.get(name)


def all_names() -> list[str]:
    return list(phones)


phone: str | None = find_phone("Olivia")
print(phone if phone is not None else "Not found")
print(all_names())
