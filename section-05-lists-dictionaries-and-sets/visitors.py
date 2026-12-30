visits = ["Emma", "Jack", "Emma", "Olivia", "Jack", "Emma"]
people = set(visits)

print("Visits:", len(visits))
print("Different people:", len(people))

name = input("Name (or done): ")
while name != "done":
    if name in people:
        print("Yes, was here")
    else:
        print("No, never seen")
    name = input("Name (or done): ")
