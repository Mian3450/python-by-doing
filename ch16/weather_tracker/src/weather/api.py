# Weather API client
import requests
from .models import WeatherRecord


class WeatherAPI:
    BASE = "https://wttr.in"

    def __init__(self, timeout=10):
        self.timeout = timeout

    def get_current(self, city):
        """Fetch current weather."""
        url = (
            f"{self.BASE}/{city}"
            f"?format=j1"
        )
        try:
            resp = requests.get(
                url,
                timeout=self.timeout,
            )
            resp.raise_for_status()
        except requests.ConnectionError:
            raise ConnectionError(
                "No internet connection"
            )
        except requests.HTTPError:
            raise ValueError(
                f"City not found: "
                f"{city}"
            )

        data = resp.json()
        c = data[
            "current_condition"
        ][0]

        return WeatherRecord(
            city=city,
            temp_c=int(c["temp_C"]),
            condition=(
                c["weatherDesc"][0]
                ["value"]
            ),
            humidity=int(
                c["humidity"]
            ),
            wind_kmh=int(
                c["windspeedKmph"]
            ),
        )
