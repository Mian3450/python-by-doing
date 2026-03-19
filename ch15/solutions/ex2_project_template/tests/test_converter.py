from converter.main import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
)


def test_boiling_point():
    result = celsius_to_fahrenheit(100)
    assert result == 212.0


def test_freezing_point():
    result = fahrenheit_to_celsius(32)
    assert result == 0.0


def test_round_trip():
    original = 25.0
    converted = fahrenheit_to_celsius(
        celsius_to_fahrenheit(original)
    )
    assert abs(converted - original) < 0.01


def test_body_temp():
    result = celsius_to_fahrenheit(37)
    assert abs(result - 98.6) < 0.1
