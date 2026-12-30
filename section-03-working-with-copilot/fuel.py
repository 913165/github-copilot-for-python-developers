distance = float(input("Distance in km: "))
litres_per_100_km = float(input("Litres per 100 km: "))
price_per_litre = float(input("Price per litre: "))
people = int(input("Number of people: "))

cost_per_person = distance * litres_per_100_km / 100 * price_per_litre / people
print(f"Total cost {cost_per_person * people:.2f}")
print(f"Each person pays {cost_per_person:.2f}")
