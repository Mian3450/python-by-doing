# Database layer for weather storage
import sqlite3
from .models import WeatherRecord

CREATE_SQL = """
    CREATE TABLE IF NOT EXISTS
    weather (
        id INTEGER PRIMARY KEY,
        city TEXT NOT NULL,
        temp_c INTEGER,
        condition TEXT,
        humidity INTEGER,
        wind_kmh INTEGER,
        timestamp TEXT
    )
"""

INSERT_SQL = """
    INSERT INTO weather
    (city, temp_c, condition,
     humidity, wind_kmh, timestamp)
    VALUES (?, ?, ?, ?, ?, ?)
"""


class WeatherDB:
    def __init__(self, db_path):
        self.db_path = db_path
        self._setup()

    def _setup(self):
        with self._connect() as conn:
            conn.execute(CREATE_SQL)

    def _connect(self):
        conn = sqlite3.connect(
            self.db_path
        )
        conn.row_factory = sqlite3.Row
        return conn

    def save(self, record):
        """Save a weather record."""
        with self._connect() as conn:
            conn.execute(
                INSERT_SQL, (
                    record.city,
                    record.temp_c,
                    record.condition,
                    record.humidity,
                    record.wind_kmh,
                    record.timestamp,
                ),
            )

    def get_history(self, city=None):
        """Get weather history."""
        with self._connect() as conn:
            if city:
                rows = conn.execute(
                    "SELECT * FROM weather"
                    " WHERE city = ?"
                    " ORDER BY timestamp",
                    (city,),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM weather"
                    " ORDER BY timestamp",
                ).fetchall()
        return [
            WeatherRecord(
                city=r["city"],
                temp_c=r["temp_c"],
                condition=(
                    r["condition"]
                ),
                humidity=r["humidity"],
                wind_kmh=r["wind_kmh"],
                timestamp=(
                    r["timestamp"]
                ),
            )
            for r in rows
        ]
