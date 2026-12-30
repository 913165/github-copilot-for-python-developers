def ticket_price(age, weekend=False):
    price = 5 if age < 12 else 10
    if weekend:
        price += 2
    print(f"Age {age}: {price}")


ticket_price(8)
ticket_price(30)
ticket_price(30, weekend=True)
