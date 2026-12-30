def order(drink: str, size: str = "medium", sugar: int = 0) -> None:
    print(f"One {size} {drink}, please. Sugar: {sugar}.")


order("latte")
order("tea", "large")
order("mocha", sugar=2)
order(sugar=1, drink="espresso", size="small")
