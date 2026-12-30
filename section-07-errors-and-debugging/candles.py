while True:
    try:
        age = int(input("How old are you? "))
    except ValueError:
        print("Please type a number, like 8.")
    else:
        break

print(f"We need {age} candles.")
