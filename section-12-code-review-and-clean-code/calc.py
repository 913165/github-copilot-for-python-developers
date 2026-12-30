DISCOUNT_FACTOR = 0.9
FREE_SHIPPING_THRESHOLD = 50
SHIPPING_COST = 4.99


def calculate_total(items, first_name, last_name, apply_discount):
    total = 0
    for item in items:
        if item[1] > 0:
            if item[2] > 0:
                if apply_discount == True:
                    total = total + item[1] * item[2] * DISCOUNT_FACTOR
                else:
                    total = total + item[1] * item[2]
    if total < FREE_SHIPPING_THRESHOLD:
        total = total + SHIPPING_COST
    print("Dear " + first_name + " " + last_name)
    print("Your total is " + str(total))
    return total


calculate_total([("soap", 3, 2.5), ("towel", 2, 12.0)], "Emma", "Wilson", True)
