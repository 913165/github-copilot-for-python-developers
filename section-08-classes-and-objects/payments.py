from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class Card(Payment):
    def pay(self, amount):
        print(f"Card: {amount} paid")


class Voucher(Payment):
    def __init__(self, value):
        self.value = value

    def pay(self, amount):
        self.value -= amount
        print(f"Voucher: {amount} paid, {self.value} left")


class Cash(Payment):
    def __init__(self, money):
        self.money = money

    def pay(self, amount):
        print(f"Cash: {amount} paid, {self.money - amount} back")


def checkout(amount, payment):
    print("Please wait")
    payment.pay(amount)


checkout(30, Card())
checkout(30, Voucher(50))
checkout(30, Cash(50))
