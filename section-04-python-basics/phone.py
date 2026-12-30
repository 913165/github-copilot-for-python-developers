phone_number = "9876543210"
hidden_number = "*" * (len(phone_number) - 4) + phone_number[-4:]

print(hidden_number)
