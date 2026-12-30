class Train:
    def __init__(self, city):
        self.city = city

    def announce(self):
        print("Next stop:", self.city)

train = Train("Oslo")
train.announce()
