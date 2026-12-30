class BankBox:
    def __init__(self):
        self.coins = []

    def put(self, coin):
        if coin <= 0:
            raise ValueError("A coin must be bigger than 0")
        self.coins.append(coin)

    def total(self):
        return sum(self.coins)
