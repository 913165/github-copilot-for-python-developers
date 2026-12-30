def add_guest(name, guests=None):
    if guests is None:
        guests = []
    guests.append(name)
    print(guests)

add_guest("Emma")
add_guest("Jack")
