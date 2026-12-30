def show_card(name, **details):
    print(name)
    for key, value in details.items():
        print(f"{key}: {value}")


show_card("Emma", city="Paris", job="Baker")
show_card("Jack", city="Rome", age=30, pet="Dog")
