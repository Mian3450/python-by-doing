# Tests for database layer
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).parent.parent / "src")
)

from weather.models import WeatherRecord
from weather.db import WeatherDB


def test_save_and_retrieve(tmp_path):
    db_path = tmp_path / "test.db"
    db = WeatherDB(str(db_path))

    record = WeatherRecord(
        "London", 12, "Cloudy",
        72, 15, "2026-03-18 14:00",
    )
    db.save(record)

    history = db.get_history("London")
    assert len(history) == 1
    assert history[0].city == "London"
    assert history[0].temp_c == 12


def test_empty_history(tmp_path):
    db_path = tmp_path / "test.db"
    db = WeatherDB(str(db_path))
    history = db.get_history()
    assert history == []


def test_filter_by_city(tmp_path):
    db_path = tmp_path / "test.db"
    db = WeatherDB(str(db_path))

    r1 = WeatherRecord(
        "London", 12, "Cloudy",
        72, 15, "2026-03-18 14:00",
    )
    r2 = WeatherRecord(
        "Paris", 20, "Sunny",
        50, 10, "2026-03-18 14:05",
    )
    db.save(r1)
    db.save(r2)

    london = db.get_history("London")
    assert len(london) == 1

    all_recs = db.get_history()
    assert len(all_recs) == 2
