minutes = int(input("How many minutes was the car parked? "))
hours = (minutes + 59) // 60
price = hours * 3
print(f"Price: ${price:.2f}")
