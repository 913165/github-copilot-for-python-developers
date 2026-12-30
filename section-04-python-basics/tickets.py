name = input("Name: ")
age = int(input("Age: "))
tickets = int(input("How many tickets? "))

if age < 12:
    price = 5
else:
    price = 8

for number in range(1, tickets + 1):
    print(f"Ticket {number} for {name}")

print(f"Total price: {price * tickets}")
