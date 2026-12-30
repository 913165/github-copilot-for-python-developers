from ticket import ticket_price


def test_small_child():
    assert ticket_price(3) == 0


def test_teenager():
    assert ticket_price(15) == 5


def test_adult():
    assert ticket_price(30) == 12
