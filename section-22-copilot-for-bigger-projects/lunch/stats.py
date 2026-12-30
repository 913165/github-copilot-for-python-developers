import logging

lunch = logging.getLogger("lunch")


def count_dish_orders(
    orders: list[dict[str, str]],
    dish: str,
) -> int:
    lunch.debug("Counting orders for dish: %s", dish)
    return sum(order["dish"] == dish for order in orders)
