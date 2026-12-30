class Backpack:
    def __init__(self):
        self.items = []

    def pack(self, item):
        self.items.append(item)

emma = Backpack()
jack = Backpack()
emma.pack("Map")
print("Jack has", jack.items)
