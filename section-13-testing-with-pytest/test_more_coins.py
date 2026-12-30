def test_three_more(filled_box):
    for coin in [1, 1, 1]:
        filled_box.put(coin)
    assert filled_box.total() == 18
