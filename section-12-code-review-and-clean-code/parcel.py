def parcel_price(weight, express=False):
    """Calculate the price of sending a parcel.

    Args:
        weight: Parcel weight in kilograms, greater than 0 and at most 30.
        express: Whether to add express delivery.

    Returns:
        The parcel price.

    Raises:
        ValueError: If the weight is not greater than 0 and at most 30.

    Example:
        >>> parcel_price(1.5)
        4.5
    """
    if weight <= 0 or weight > 30:
        raise ValueError("Weight must be between 0 and 30 kilograms")
    price = 4.5 if weight <= 2 else 6.9 if weight <= 10 else 12.9
    return price + 5 if express else price


print(parcel_price(1.5))
print(parcel_price(12, express=True))
