def plan_party(guests, budget):
    kids = 0
    adults = 0
    for name, age in guests:
        if age < 12:
            kids = kids + 1
        else:
            adults = adults + 1
    pizzas = (kids * 2 + adults * 3 + 7) // 8
    juice = kids * 2 + adults
    cost = pizzas * 11.5 + juice * 1.2
    if len(guests) > 10:
        cost = cost + 80
    if cost > budget:
        answer = "Too expensive"
    else:
        answer = "Let's go"
    print("Guests:", len(guests), "Kids:", kids)
    print("Pizzas:", pizzas, "Juice:", juice)
    print("Cost:", cost)
    print(answer)


plan_party([("Lily", 8), ("Noah", 9), ("Emma", 34), ("Jack", 36)], 60)
