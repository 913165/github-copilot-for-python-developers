import csv
from pathlib import Path

import pytest

from ticket import ticket_price


def read_cases():
    path = Path(__file__).parent / "ticket_cases.csv"
    with path.open(newline="") as file:
        return [
            (int(row["age"]), int(row["price"]))
            for row in csv.DictReader(file)
        ]


@pytest.mark.parametrize("age, price", read_cases())
def test_ticket_price(age, price):
    assert ticket_price(age) == price
