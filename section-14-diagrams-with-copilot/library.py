class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.lent_to = None


class Member:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow(self, book):
        book.lent_to = self
        self.books.append(book)


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)
