# 02_good_tests.py
# Arrange-Act-Assert pattern
# Run with: pytest 02_good_tests.py


def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def test_average_of_three():
    # Arrange: set up test data
    grades = [90, 80, 70]

    # Act: call the function
    result = calculate_average(grades)

    # Assert: check the result
    assert result == 80.0


def test_average_single_value():
    assert calculate_average([42]) == 42.0


def test_average_empty_list():
    assert calculate_average([]) == 0


def test_average_with_decimals():
    grades = [3.5, 4.0, 3.0]
    result = calculate_average(grades)
    assert round(result, 2) == 3.5
