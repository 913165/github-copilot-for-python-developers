while True:
    command = input("Enter a command: ")

    match command.split():
        case ["go", steps] if steps.isdigit():
            print(f"The robot goes {steps} steps.")
        case ["turn", direction]:
            print(f"The robot turns {direction}.")
        case ["stop"]:
            break
        case _:
            print("I do not understand.")
