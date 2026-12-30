def print_line():
    """Print a line of stars."""
    print("*" * 30)


def print_invitation():
    """Print a garden party invitation."""
    print_line()
    print("Garden Party")
    print("Saturday at 5 pm")
    print_line()


count = int(input("How many invitations do you need? "))
for _ in range(count):
    print_invitation()
