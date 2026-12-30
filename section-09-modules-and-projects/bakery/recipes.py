FLOUR = {
    "bread": 500,
    "roll": 80,
    "cake": 300,
}


def flour_for(product, count):
    return FLOUR[product] * count
