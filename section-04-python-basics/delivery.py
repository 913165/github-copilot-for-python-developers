order = float(input("Order price: "))

if order >= 40:
    delivery = 0
else:
    delivery = 5

print(f"Delivery: {delivery:.2f}")
print(f"Total: {order + delivery:.2f}")
