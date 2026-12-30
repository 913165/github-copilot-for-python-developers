def show_error(function):
    try:
        function()
    except Exception as error:
        print(type(error).__name__, error)


show_error(lambda: 7 + "7")
show_error(lambda: [1, 2][5])
show_error(lambda: {"tea": 3}["milk"])
show_error(lambda: "hello".push("!"))
show_error(lambda: int("ten"))
