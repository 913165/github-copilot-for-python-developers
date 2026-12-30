with open("runs.txt") as file:
    total = sum(float(line.split(";")[1].split()[0]) for line in file)
print(total)
