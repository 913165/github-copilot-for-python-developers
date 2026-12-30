operations = {
    "+": lambda first, second: first + second,
    "-": lambda first, second: first - second,
    "*": lambda first, second: first * second,
    "/": lambda first, second: first / second
}

first_number = float(input("First number: "))
sign = input("Sign: ")
second_number = float(input("Second number: "))

if sign in operations:
    print(operations[sign](first_number, second_number))
else:
    print("I do not know this sign")
