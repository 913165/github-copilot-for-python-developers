import json
from pathlib import Path

file_path = Path("books.json")

if file_path.exists():
    with open(file_path, encoding="utf-8") as file:
        books = json.load(file)
else:
    books = []

title = input("Which book? ")
books.append({"title": title, "read": False})

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(books, file, indent=2)

print(f"There are {len(books)} books in the list.")
