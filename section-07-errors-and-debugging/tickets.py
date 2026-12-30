try:
    tickets = int(input("How many tickets? "))
    print("Price:", tickets * 9)
except ValueError:
    print("Please type a number")
