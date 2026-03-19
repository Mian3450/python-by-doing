# Exercise 3: Weather Reporter
import requests


def get_weather(city):
    """Fetch weather for a city."""
    url = (
        f"https://wttr.in/{city}"
        f"?format=j1"
    )
    resp = requests.get(
        url, timeout=10
    )
    resp.raise_for_status()
    data = resp.json()
    c = data["current_condition"][0]
    return {
        "city": city,
        "temp": c["temp_C"],
        "humidity": c["humidity"],
        "desc": (
            c["weatherDesc"][0]["value"]
        ),
    }


def compare_cities(cities):
    """Compare weather in cities."""
    print(
        f"{'City':<12}"
        f"{'Temp':>6}"
        f"{'Humid':>7}"
        f"  {'Desc'}"
    )
    print("-" * 45)
    for city in cities:
        try:
            w = get_weather(city)
            print(
                f"{w['city']:<12}"
                f"{w['temp']:>4}°C"
                f"{w['humidity']:>6}%"
                f"  {w['desc']}"
            )
        except Exception as e:
            print(
                f"{city:<12} Error: {e}"
            )


if __name__ == "__main__":
    compare_cities(
        ["London", "Paris", "Tokyo"]
    )
