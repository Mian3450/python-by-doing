# Reusable weather API client
import requests


class WeatherClient:
    """Client for wttr.in API."""
    BASE = "https://wttr.in"

    def __init__(self, timeout=10):
        self.timeout = timeout

    def _get(self, city):
        """Make API request."""
        url = (
            f"{self.BASE}/{city}"
            f"?format=j1"
        )
        resp = requests.get(
            url, timeout=self.timeout
        )
        resp.raise_for_status()
        return resp.json()

    def current(self, city):
        """Get current weather."""
        data = self._get(city)
        c = data[
            "current_condition"
        ][0]
        return {
            "city": city,
            "temp_c": c["temp_C"],
            "desc": (
                c["weatherDesc"][0]
                ["value"]
            ),
            "humidity": c["humidity"],
        }


# Demo
if __name__ == "__main__":
    w = WeatherClient()
    try:
        info = w.current("London")
        print(
            f"{info['city']}: "
            f"{info['temp_c']}°C, "
            f"{info['desc']}"
        )
    except requests.HTTPError as e:
        print(f"Error: {e}")
    except requests.ConnectionError:
        print("No internet")
