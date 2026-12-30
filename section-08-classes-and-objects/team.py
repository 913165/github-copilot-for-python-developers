class Player:
    def __init__(self, name, number):
        self.name = name
        self.number = number


class Team:
    def __init__(self, name):
        self.name = name
        self.players = []

    def add(self, player):
        self.players.append(player)

    def show(self):
        print(self.name)
        for player in self.players:
            print(f"{player.number} {player.name}")


lions = Team("Lions")
lions.add(Player("Jack", 7))
lions.add(Player("Olivia", 10))
lions.show()
