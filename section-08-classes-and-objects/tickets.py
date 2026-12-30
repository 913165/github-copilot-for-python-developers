class Ticket:
    sold = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Ticket.sold += 1

    @classmethod
    def report(cls):
        print(f"{cls.sold} tickets sold")

    @classmethod
    def for_child(cls, name):
        return cls(name, 5)


emma = Ticket("Emma", 12)
jack = Ticket("Jack", 12)
lily = Ticket.for_child("Lily")

print(lily.name, lily.price)
Ticket.report()
