guests = []

while True:
    name = input("Guest name (or done): ")
    if name == "done":
        break
    if name in guests:
        print("Already invited")
    else:
        guests.append(name)

print("Number of guests:", len(guests))
for number, guest in enumerate(guests, start=1):
    print(f"{number}. {guest}")
