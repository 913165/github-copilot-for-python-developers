try:
    cookies = int(input("How many cookies? "))
    kids = int(input("How many kids? "))
    each = cookies // kids
    left = cookies % kids
    print(f"Each kid gets {each} cookies.")
    print(f"Cookies left: {left}")
except ValueError:
    print("Please type a number.")
except ZeroDivisionError:
    print("No kids, no cookies.")
