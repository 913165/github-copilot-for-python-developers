from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    pages: int

    def is_long(self):
        return self.pages > 300


first = Book("River Stories", "Emma Hill", 320)
second = Book("River Stories", "Emma Hill", 320)

print(first)
print(first == second)
print(first.is_long())
