import random

guests = ["Emma", "Jack", "Olivia", "Lily", "Noah"]
draw = random.sample(guests, 3)
table_number = random.randint(1, 12)

print("Winner:", draw[0])
print("Helpers:", draw[1], "and", draw[2])
print("Table number:", table_number)
