import pytest

from bank_box import BankBox


def test_total_of_two_coins():
    box = BankBox()
    box.put(5)
    box.put(10)
    assert box.total() == 15


def test_negative_coin_raises_error():
    box = BankBox()
    with pytest.raises(ValueError, match="bigger"):
        box.put(-1)
