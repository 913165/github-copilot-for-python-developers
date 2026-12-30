try:
    days = int(input("How many days is your trip? "))
except ValueError:
    print("Error: Please enter a positive whole number of days.")
    raise SystemExit(1)

if days <= 0:
    print("Error: Please enter a positive whole number of days.")
    raise SystemExit(1)

weather = input("Will the weather be hot or cold? ").strip().lower()
if weather not in ("hot", "cold"):
    print("Error: Please enter hot or cold.")
    raise SystemExit(1)

print("\nPacking list:")
print(f"- {days} shirt(s)")
print(f"- {days} pair(s) of socks")
print("- Shoes")
print("- Pants")
print("- Toothbrush")
print("- Toothpaste")
print("- Phone charger")

if weather == "hot":
    print("- Shorts")
    print("- Sunscreen")
else:
    print("- Sweater")
    print("- Jacket")
