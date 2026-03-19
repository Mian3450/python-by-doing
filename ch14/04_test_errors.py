# 04_test_errors.py
# Testing exceptions with pytest.raises
# Run with: pytest 04_test_errors.py

import pytest


def divide(a, b):
    if b == 0:
        raise ValueError(
            "Cannot divide by zero"
        )
    return a / b


def test_divide_normal():
    assert divide(10, 2) == 5.0


def test_divide_negative():
    assert divide(-10, 2) == -5.0


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_zero_message():
    with pytest.raises(
        ValueError, match="zero"
    ):
        divide(10, 0)


def test_divide_returns_float():
    result = divide(7, 2)
    assert result == 3.5
