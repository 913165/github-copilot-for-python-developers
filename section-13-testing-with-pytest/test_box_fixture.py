def test_total(filled_box):
    assert filled_box.total() == 15


def test_number_of_coins(filled_box):
    assert len(filled_box.coins) == 2


def test_one_more_coin(filled_box):
    filled_box.put(2)
    assert filled_box.total() == 17
