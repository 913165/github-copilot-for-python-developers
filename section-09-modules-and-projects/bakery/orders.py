from .recipes import flour_for


def total_flour(order):
    total = 0
    for product, count in order.items():
        total += flour_for(product, count)
    return total
