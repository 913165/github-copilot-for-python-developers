import pytest

from bank_box import BankBox


def test_minus():
    box = BankBox()
    with pytest.raises(ValueError):
        box.put(-1)
