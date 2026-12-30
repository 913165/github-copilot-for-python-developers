class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price, count=1):
        if count < 1:
            raise ValueError("count must be 1 or more")
        self.items.append((name, price, count))

    def total(self, code=None):
        total = sum(price * count for name, price, count in self.items)
        if code == "SAVE10" and total >= 50:
            total = total * 0.9
        return round(total, 2)
