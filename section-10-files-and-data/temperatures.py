def numbers(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            yield float(line)


print(max(numbers("temperatures.txt")))
