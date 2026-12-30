import pytest

from ticket import ticket_price


@pytest.mark.parametrize(
    "age, price",
    [(0, 0), (5, 0), (6, 5), (17, 5), (18, 12), (90, 12)],
    ids=["baby", "last free year", "first paid year",
         "last child year", "first adult year", "grandma"],
)
def test_ticket_price(age, price):
    assert ticket_price(age) == price
