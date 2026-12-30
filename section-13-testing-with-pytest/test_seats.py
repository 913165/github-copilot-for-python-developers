from seats import free_seats


def test_free_seats():
    all_seats = 100
    sold = 30
    result = free_seats(all_seats, sold)
    assert result == 70
