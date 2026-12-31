from parking_tools.fees import calculate_fee, hours_from_minutes


def test_one_hour_fee():
    assert calculate_fee("two-wheeler", 1) == 10
    assert calculate_fee("four-wheeler", 1) == 30


def test_three_hour_fee():
    assert calculate_fee("two-wheeler", 3) == 10 + 2 * 5
    assert calculate_fee("four-wheeler", 3) == 30 + 2 * 15


def test_daily_cap():
    assert calculate_fee("two-wheeler", 30) == 200
    assert calculate_fee("four-wheeler", 30) == 200


def test_forty_five_minutes_four_wheeler():
    hours = hours_from_minutes(45)
    assert hours == 1
    assert calculate_fee("four-wheeler", hours) == 30


def test_sixty_one_minutes_four_wheeler():
    hours = hours_from_minutes(61)
    assert hours == 2
    assert calculate_fee("four-wheeler", hours) == 45