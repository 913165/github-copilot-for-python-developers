def take_photo(money):
    print("Light on")
    try:
        money = int(money)
        if money < 5:
            print("Not enough money")
            return False
        print("Smile")
        return True
    except ValueError:
        print("Please put in a coin")
        return False
    finally:
        print("Light off")


print(take_photo("5"))
print(take_photo("2"))
print(take_photo("button"))
