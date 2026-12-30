def shout(func):
    def wrapper():
        print("Hey!")
        func()
    return wrapper

@shout
def hello():
    print("Hello")

hello()
