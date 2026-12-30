total = 0
bill = "------------------------\n"

while True:
    order = input("Order or done: ").lower()

    if order == "done":
        break

    match order:
        case "coffee":
            price = 3.50
        case "tea":
            price = 2.80
        case "cake":
            price = 4.20
        case _:
            print("Sorry, we do not have this.")
            continue

    quantity = int(input("How many? "))
    total += price * quantity
    bill += f"{quantity} x {order:<15}{price * quantity:>5.2f}\n"

if total >= 20:
    discount = total * 0.10
else:
    discount = 0

bill += "------------------------\n"
bill += f"{'Total':<19}{total:>5.2f}\n"
bill += f"{'Discount':<19}{-discount:>5.2f}\n"
bill += f"{'To pay':<19}{total - discount:>5.2f}\n"
print(bill, end="")
