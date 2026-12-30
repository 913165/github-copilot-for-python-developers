from lunch.stats import count_dish_orders


def test_count_dish_orders() -> None:
    orders = [
        {"name": "Alex", "dish": "soup"},
        {"name": "Sam", "dish": "pasta"},
        {"name": "Jo", "dish": "soup"},
    ]

    assert count_dish_orders(orders, "soup") == 2
