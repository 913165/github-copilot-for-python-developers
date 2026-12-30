def check_height(height):
    if height < 120:
        raise ValueError("You must be at least 120 cm tall.")
    print("Enjoy the ride.")


try:
    check_height(140)
    check_height(110)
except ValueError as error:
    print(error)
