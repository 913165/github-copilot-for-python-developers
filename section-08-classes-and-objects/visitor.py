class Visitor:
    count = 0

    def __init__(self, name):
        self.name = name
        Visitor.count += 1

Visitor("Emma")
Visitor("Jack")
print("Visitors:", Visitor.count)
