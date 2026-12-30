temperature = int(input("Temperature outside: "))

if temperature < 10:
    print("Take a warm coat.")
elif temperature < 20:
    print("Take a jacket.")
else:
    print("A T-shirt is fine.")

rain = input("Does it rain? (yes or no): ")
if rain.lower() == "yes" and temperature < 20:
    print("Wear boots.")
