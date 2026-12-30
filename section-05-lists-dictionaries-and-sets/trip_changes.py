cities = ["Rome", "Paris", "Lisbon"]
start_date = (12, 6, 2027)
costs = {"flight": 240, "hotel": 380, "food": 150}
languages = {"Italian", "French", "Portuguese", "French"}

cities.append("Madrid")
costs["food"] = 180
costs["taxi"] = 60
languages.update({"Spanish", "Italian"})

print("Cities:", cities)
print("Start date:", start_date)
print("Costs:", costs)
print("Languages:", languages)
print("Total costs:", sum(costs.values()))
