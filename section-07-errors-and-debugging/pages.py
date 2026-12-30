try:
    pages = int(input("Pages: "))
    print("Half:", pages / 2)
except ValueError:
    print("That is not a number")
