class NotEnoughMoneyError(Exception):
    pass


class WrongAmountError(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise WrongAmountError("The amount must be more than 0")
    if amount % 500 != 0:
        raise WrongAmountError("I only have notes of 500 rupees")
    if amount > balance:
        raise NotEnoughMoneyError(f"You only have {balance} rupees.")
    return balance - amount


balance = 5000

try:
    while True:
        entry = input("Enter amount (or q to quit): ")
        if entry == "q":
            break
        try:
            amount = int(entry)
            balance = withdraw(balance, amount)
            print(f"New balance: {balance} rupees.")
        except NotEnoughMoneyError as error:
            print(error)
        except WrongAmountError as error:
            print(error)
        except ValueError:
            print("Please type a number")
finally:
    print("Please take your card")
