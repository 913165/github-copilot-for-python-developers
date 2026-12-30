class Suitcase:
    def __init__(self, owner, limit=20):
        self.owner = owner
        self.limit = limit
        self.weight = 0

    def pack(self, item, kilos):
        if self.weight + kilos > self.limit:
            print(f"No space for {item}")
        else:
            self.weight += kilos
            print(f"{self.owner} packs {item}")

    def show(self):
        print(f"{self.owner}: {self.weight} of {self.limit} kilos")


emma = Suitcase("Emma")
emma.pack("Jacket", 2)
emma.pack("Books", 7)

jack = Suitcase("Jack", 8)
jack.pack("Boots", 9)

emma.show()
jack.show()
