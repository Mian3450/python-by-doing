# Tests for CSV export
import csv
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).parent.parent / "src")
)

from weather.models import WeatherRecord
from weather.export import export_csv


def test_export_creates_file(tmp_path):
    path = tmp_path / "out.csv"
    records = [
        WeatherRecord(
            "London", 12, "Cloudy",
            72, 15, "2026-03-18",
        ),
    ]
    count = export_csv(
        records, str(path)
    )
    assert count == 1
    assert path.exists()


def test_export_content(tmp_path):
    path = tmp_path / "out.csv"
    records = [
        WeatherRecord(
            "Paris", 20, "Sunny",
            50, 10, "2026-03-18",
        ),
    ]
    export_csv(records, str(path))

    with open(path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    assert len(rows) == 1
    assert rows[0]["city"] == "Paris"
    assert rows[0]["temp_c"] == "20"


def test_export_empty(tmp_path):
    path = tmp_path / "out.csv"
    count = export_csv([], str(path))
    assert count == 0
    assert path.exists()
