def order(drink, size="medium", sugar=0):
    print(f"One {size} {drink}, please. Sugar: {sugar}.")


order("latte")
order("tea", "large")
order("mocha", sugar=2)
order(sugar=1, drink="espresso", size="small")
