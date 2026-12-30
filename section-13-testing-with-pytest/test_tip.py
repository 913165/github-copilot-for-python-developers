from tip import tip_for


def test_tip():
    assert tip_for(20, 10) == 2
    assert tip_for(50, 20) == 10
