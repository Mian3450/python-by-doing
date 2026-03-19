# Using installed packages
# First run: pip install requests

# This is a demo / teaser for Ch.12
# Only run if requests is installed.

try:
    import requests

    resp = requests.get(
        "https://httpbin.org/json"
    )
    data = resp.json()
    title = (
        data["slideshow"]["title"]
    )
    print(f"Title: {title}")
    print(f"Status: {resp.status_code}")
except ImportError:
    print(
        "requests not installed."
        " Run: pip install requests"
    )
except Exception as e:
    print(f"Error: {e}")
