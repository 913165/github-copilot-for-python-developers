from abc import ABC, abstractmethod

class Game(ABC):
    @abstractmethod
    def play(self):
        pass

class Chess(Game):
    def play(self):
        print("Chess started")

chess = Chess()
chess.play()
