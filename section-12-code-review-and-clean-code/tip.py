from decimal import Decimal, ROUND_HALF_UP


def tip_for(amount, percent):
    if amount < 0:
        raise ValueError("Enter a bill amount of zero or more.")
    tip = amount * percent / 100
    return tip.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


print(tip_for(Decimal("48.50"), Decimal("10")))
