class TooYoungError(Exception):
    pass


class PoolFullError(Exception):
    pass


def enter_pool(name, age, people_in_pool):
    if age < 12:
        raise TooYoungError("Please bring your parents.")
    if people_in_pool >= 50:
        raise PoolFullError("Please wait ten minutes.")
    print(f"{name}: Have fun.")


visitors = [("Emma", 30, 20), ("Jack", 9, 20), ("Olivia", 25, 50)]

for name, age, people_in_pool in visitors:
    try:
        enter_pool(name, age, people_in_pool)
    except TooYoungError as error:
        print(f"{name}: Too young: {error}")
    except PoolFullError as error:
        print(f"{name}: Pool is full: {error}")
