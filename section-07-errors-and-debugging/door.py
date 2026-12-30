def open_door(code):
    if code != "1234":
        raise ValueError("Wrong code")
    print("The door is open")

open_door("9999")
