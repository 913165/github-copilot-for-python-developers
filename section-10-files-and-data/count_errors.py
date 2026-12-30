errors = 0
with open("server.log") as file:
    for line in file:
        if "ERROR" in line:
            errors += 1
print(errors)
