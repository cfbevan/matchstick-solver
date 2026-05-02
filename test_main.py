from main import can_make_move, solve


def test_can_make_move():
    assert can_make_move(0, 0, 1, 0) is False
    assert can_make_move(1, 0, 1, 1) is True
    assert can_make_move(1, 0, 2, 2) is False
    assert can_make_move(1, 0, 0, 1) is True
    assert can_make_move(1, 0, 1, 0) is False
    assert can_make_move(1, 1, 1, 0) is True
    assert can_make_move(1, 1, 1, 2) is False
    assert can_make_move(2, 0, 0, 2) is True


def test_solve():
    assert solve("3+3=5", 1) == ["2+3=5", "3+2=5"]
    assert solve("5-9=1", 1) == ["6-5=1"]
    assert solve("1-6=7", 1) == ["7-6=1"]
    assert solve("3+0=9", 1) == ["9-0=9", "3+6=9"]
    assert solve("1-8=8", 1) == ["1+8=9"]
    assert solve("2-6=7", 1) == ["2+5=7"]

    assert solve("3x3=15", 1) == ["5x3=15", "3x5=15"]
    assert solve("9x0=81", 1) == ["9x9=81"]

    assert solve("13-6=6", 1) == ["12-6=6", "13-5=8", "13-8=5"]
