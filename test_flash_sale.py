from flash_sale import insert_sorted


def test_empty():
    board = []
    assert insert_sorted(board, 59) == 0
    assert board == [59]


def test_cheapest():
    board = [49, 79, 99]
    assert insert_sorted(board, 29) == 0
    assert board == [29, 49, 79, 99]


def test_most_expensive():
    board = [49, 79, 99]
    assert insert_sorted(board, 199) == 3
    assert board == [49, 79, 99, 199]


def test_equal_prices():
    board = [49, 99, 99, 149]
    assert insert_sorted(board, 99) == 3
    assert board == [49, 99, 99, 99, 149]


def test_middle():
    board = [49, 79, 99, 149]
    assert insert_sorted(board, 89) == 2
    assert board == [49, 79, 89, 99, 149]
