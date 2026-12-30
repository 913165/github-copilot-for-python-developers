def count_guests(guests):
    kids = 0
    adults = 0
    for name, age in guests:
        if age < 12:
            kids = kids + 1
        else:
            adults = adults + 1
    return kids, adults


def food_for(kids, adults):
    pizzas = (kids * 2 + adults * 3 + 7) // 8
    juice = kids * 2 + adults
    return pizzas, juice


def cost_of(pizzas, juice, guest_count):
    cost = pizzas * 11.5 + juice * 1.2
    if guest_count > 10:
        cost = cost + 80
    return cost


def plan_party(guests, budget):
    kids, adults = count_guests(guests)
    pizzas, juice = food_for(kids, adults)
    cost = cost_of(pizzas, juice, len(guests))
    if cost > budget:
        answer = "Too expensive"
    else:
        answer = "Let's go"
    print("Guests:", len(guests), "Kids:", kids)
    print("Pizzas:", pizzas, "Juice:", juice)
    print("Cost:", cost)
    print(answer)


plan_party([("Lily", 8), ("Noah", 9), ("Emma", 34), ("Jack", 36)], 60)
