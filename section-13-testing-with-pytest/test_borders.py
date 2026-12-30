from ticket import ticket_price


def test_child():
    assert ticket_price(3) == 0


def test_adult():
    assert ticket_price(40) == 12


def test_teenager():
    assert ticket_price(17) == 5


def test_six():
    assert ticket_price(6) == 5
