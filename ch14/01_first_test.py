# 01_first_test.py
# Your first pytest test
# Run with: pytest 01_first_test.py


def add(a, b):
    return a + b


def test_add_two_numbers():
    result = add(2, 3)
    assert result == 5


def test_add_negative_numbers():
    assert add(-1, -2) == -3


def test_add_zero():
    assert add(5, 0) == 5


def test_add_floats():
    result = add(1.5, 2.5)
    assert result == 4.0
