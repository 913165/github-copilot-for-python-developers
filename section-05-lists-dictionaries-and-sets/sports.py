emma = {"tennis", "swimming", "football", "chess"}
jack = {"football", "chess", "golf"}

print("Both:", sorted(emma & jack))
print("Together:", sorted(emma | jack))
print("Only Emma:", sorted(emma - jack))
print("Only one:", sorted(emma ^ jack))
