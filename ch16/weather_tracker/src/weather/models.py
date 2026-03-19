# Data model for weather records
from dataclasses import dataclass
from datetime import datetime


@dataclass
class WeatherRecord:
    city: str
    temp_c: int
    condition: str
    humidity: int
    wind_kmh: int
    timestamp: str = ""

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = (
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M"
                )
            )

    def __str__(self):
        return (
            f"{self.city}: "
            f"{self.temp_c}°C, "
            f"{self.condition}\n"
            f"Humidity: "
            f"{self.humidity}%, "
            f"Wind: {self.wind_kmh}"
            f" km/h"
        )
