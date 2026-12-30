class Dog:
    def __init__(self, name, age, hungry):
        self.name = name
        self.age = age
        self.hungry = hungry

    def feed(self):
        self.hungry = False
        print(f"{self.name} eats")

    def show(self):
        print(f"{self.name}, {self.age} years, hungry: {self.hungry}")


bruno = Dog("Bruno", 4, True)
bella = Dog("Bella", 2, False)

bruno.show()
bruno.feed()
bruno.show()
bella.show()
