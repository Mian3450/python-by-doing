# CSV export for weather records
import csv
from pathlib import Path

FIELDS = [
    "city", "temp_c", "condition",
    "humidity", "wind_kmh",
    "timestamp",
]


def export_csv(records, filepath):
    """Export records to CSV file."""
    path = Path(filepath)
    with open(
        path, "w",
        encoding="utf-8",
        newline="",
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=FIELDS
        )
        writer.writeheader()
        for r in records:
            writer.writerow({
                "city": r.city,
                "temp_c": r.temp_c,
                "condition": (
                    r.condition
                ),
                "humidity": r.humidity,
                "wind_kmh": r.wind_kmh,
                "timestamp": (
                    r.timestamp
                ),
            })
    return len(records)
