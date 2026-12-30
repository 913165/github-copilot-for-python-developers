def calc(a, b, c, x):
    t = 0
    for i in a:
        if i[1] > 0:
            if i[2] > 0:
                if x == True:
                    t = t + i[1] * i[2] * 0.9
                else:
                    t = t + i[1] * i[2]
    if t < 50:
        t = t + 4.99
    print("Dear " + b + " " + c)
    print("Your total is " + str(t))
    return t


calc([("soap", 3, 2.5), ("towel", 2, 12.0)], "Emma", "Wilson", True)
