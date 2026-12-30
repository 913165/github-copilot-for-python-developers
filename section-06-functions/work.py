def log(func):
    def wrapper():
        print("Working")
        return func()
    return wrapper

@log
def price():
    return 20

print(price())
