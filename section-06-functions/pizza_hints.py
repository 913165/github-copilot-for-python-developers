def total_price(pizzas: int) -> float:
    total = pizzas * 9
    if pizzas > 5:
        total *= 0.9
    return total


def per_person(total: float, people: int) -> float:
    return total / people


total = total_price(6)
each = per_person(total, 4)

print(f"Total: {total:.2f}")
print(f"Each: {each:.2f}")
