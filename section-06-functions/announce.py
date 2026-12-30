def announce(function):
    def wrapper():
        print("Start")
        function()
        print("Done")

    return wrapper


@announce
def bake():
    print("The cake is in the oven")


@announce
def clean():
    print("The kitchen is clean")


bake()
clean()
