# Exercise 1 Solution: Test the Calculator
# Run with: pytest ex1_calculator.py

import pytest


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError(
            "Cannot divide by zero"
        )
    return a / b


# --- 10+ Tests ---

def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, -2) == -3


def test_add_zero():
    assert add(0, 0) == 0


def test_subtract_positive():
    assert subtract(10, 3) == 7


def test_subtract_negative_result():
    assert subtract(3, 10) == -7


def test_multiply_positive():
    assert multiply(4, 5) == 20


def test_multiply_by_zero():
    assert multiply(100, 0) == 0


def test_multiply_negatives():
    assert multiply(-3, -4) == 12


def test_divide_normal():
    assert divide(10, 2) == 5.0


def test_divide_returns_float():
    result = divide(7, 2)
    assert result == 3.5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_zero_message():
    with pytest.raises(
        ValueError, match="zero"
    ):
        divide(10, 0)


def test_add_large_numbers():
    result = add(1_000_000, 2_000_000)
    assert result == 3_000_000


def test_multiply_by_one():
    assert multiply(42, 1) == 42
