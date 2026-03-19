# Exercise 6 Solution: Coverage Demo
# Install: pip install pytest-cov
# Run: pytest ex6_coverage.py --cov=. \
#   --cov-report=term-missing
#
# This file demonstrates coverage testing
# on a small module + test suite.

import pytest


# --- Module to test ---

def categorize_age(age):
    """Categorize a person by age."""
    if age < 0:
        raise ValueError("Age cannot be neg")
    if age < 13:
        return "child"
    if age < 18:
        return "teenager"
    if age < 65:
        return "adult"
    return "senior"


def calculate_bmi(weight_kg, height_m):
    """Calculate BMI from weight/height."""
    if height_m <= 0:
        raise ValueError("Invalid height")
    if weight_kg <= 0:
        raise ValueError("Invalid weight")
    bmi = weight_kg / (height_m ** 2)
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"


def parse_score(text):
    """Parse a score like '85/100'."""
    if "/" not in text:
        raise ValueError("Expected '/'")
    parts = text.split("/")
    score = int(parts[0])
    total = int(parts[1])
    if total == 0:
        raise ValueError("Total cannot be 0")
    return round(score / total * 100, 1)


# --- Tests: start with some gaps ---

def test_child():
    assert categorize_age(5) == "child"


def test_teenager():
    assert categorize_age(15) == "teenager"


def test_adult():
    assert categorize_age(30) == "adult"


def test_senior():
    assert categorize_age(70) == "senior"


def test_negative_age():
    with pytest.raises(ValueError):
        categorize_age(-1)


def test_bmi_normal():
    result = calculate_bmi(70, 1.75)
    assert result == "normal"


def test_bmi_underweight():
    result = calculate_bmi(45, 1.75)
    assert result == "underweight"


def test_bmi_overweight():
    result = calculate_bmi(85, 1.75)
    assert result == "overweight"


def test_bmi_obese():
    result = calculate_bmi(120, 1.75)
    assert result == "obese"


def test_bmi_zero_height():
    with pytest.raises(ValueError):
        calculate_bmi(70, 0)


def test_bmi_zero_weight():
    with pytest.raises(ValueError):
        calculate_bmi(0, 1.75)


def test_parse_score_normal():
    assert parse_score("85/100") == 85.0


def test_parse_score_perfect():
    assert parse_score("100/100") == 100.0


def test_parse_score_no_slash():
    with pytest.raises(ValueError):
        parse_score("85")


def test_parse_score_zero_total():
    with pytest.raises(ValueError):
        parse_score("85/0")


def test_parse_score_partial():
    result = parse_score("1/3")
    assert result == 33.3


# Thoughts on 100% coverage:
#
# 100% line coverage means every line ran
# during tests. But it does NOT mean every
# *behavior* is tested. You can cover a line
# without checking its result.
#
# Diminishing returns kick in around 85-90%.
# The last 10% often means testing trivial
# getters, __repr__ methods, or impossible
# edge cases. That time is better spent
# writing integration tests or testing real
# user workflows.
#
# Coverage is a useful metric, not a goal.
# A codebase at 70% with meaningful tests
# beats one at 100% with shallow assertions.
