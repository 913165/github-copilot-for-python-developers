def make_coffee(cups):
    print("Machine on")
    try:
        cups = int(cups)
    except ValueError:
        print("That is not a number.")
    else:
        print(f"Making {cups} cups")
    finally:
        print("Machine off")


make_coffee("2")
print()
make_coffee("two")
