# Tests for weather data model
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(
    0, str(Path(__file__).parent.parent / "src")
)

from weather.models import WeatherRecord


def test_create_record():
    r = WeatherRecord(
        "London", 12, "Cloudy", 72, 15
    )
    assert r.city == "London"
    assert r.temp_c == 12
    assert r.condition == "Cloudy"
    assert r.humidity == 72
    assert r.wind_kmh == 15
    assert r.timestamp != ""


def test_str_format():
    r = WeatherRecord(
        "Paris", 20, "Sunny", 50, 10
    )
    text = str(r)
    assert "Paris" in text
    assert "20°C" in text
    assert "Sunny" in text


def test_custom_timestamp():
    r = WeatherRecord(
        "Tokyo", 8, "Rain", 80, 20,
        timestamp="2026-03-18 14:00",
    )
    assert r.timestamp == (
        "2026-03-18 14:00"
    )
