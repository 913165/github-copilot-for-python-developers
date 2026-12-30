import pytest

from shop import Cart


@pytest.fixture
def cart():
    return Cart()


def test_empty_cart(cart):
    assert cart.total() == 0


def test_two_products(cart):
    cart.add("Bread", 3, 2)
    cart.add("Milk", 2)
    assert cart.total() == 8


def test_wrong_count(cart):
    with pytest.raises(ValueError):
        cart.add("Bread", 3, 0)


@pytest.mark.parametrize(
    ("price", "expected"),
    [(49.99, 49.99), (50, 45.0), (60, 54.0)],
)
def test_save10(cart, price, expected):
    cart.add("Product", price)
    assert cart.total("SAVE10") == expected
