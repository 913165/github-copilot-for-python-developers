import pytest

from bank_box import BankBox


@pytest.fixture
def filled_box():
    box = BankBox()
    box.put(5)
    box.put(10)
    return box
