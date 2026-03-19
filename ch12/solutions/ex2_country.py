# Exercise 2: Country Info
import requests

BASE = (
    "https://restcountries.com"
    "/v3.1/name"
)


def country_info(name):
    """Fetch country details."""
    try:
        resp = requests.get(
            f"{BASE}/{name}",
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()[0]
    except requests.HTTPError:
        print(f"Country {name} "
              f"not found")
        return
    except (IndexError, KeyError):
        print("Unexpected response")
        return

    official = (
        data["name"]["official"]
    )
    capital = data.get(
        "capital", ["N/A"]
    )[0]
    pop = data.get("population", 0)
    region = data.get("region", "?")
    langs = data.get("languages", {})
    lang_str = ", ".join(langs.values())

    print(f"Country: {official}")
    print(f"Capital: {capital}")
    print(f"Population: {pop:,}")
    print(f"Region: {region}")
    print(f"Languages: {lang_str}")


if __name__ == "__main__":
    country_info("france")
