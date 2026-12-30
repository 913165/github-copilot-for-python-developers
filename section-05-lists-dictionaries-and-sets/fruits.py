fruits = ["banana", "Kiwi", "apple", "Fig"]

print("Normal:", sorted(fruits))
print("Ignoring case:", sorted(fruits, key=str.lower))
print("By length:", sorted(fruits, key=len))
