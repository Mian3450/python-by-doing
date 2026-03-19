# API error handling
import requests


def fetch_data(url):
    """Fetch URL with full error handling."""
    try:
        resp = requests.get(
            url, timeout=10
        )
        resp.raise_for_status()
        return resp.json()
    except requests.ConnectionError:
        print("Network error")
    except requests.Timeout:
        print("Request timed out")
    except requests.HTTPError as e:
        code = e.response.status_code
        if code == 404:
            print("Not found")
        elif code == 429:
            print("Rate limited")
        else:
            print(f"HTTP error {code}")
    except ValueError:
        print("Invalid JSON response")
    return None


# Test: working URL
data = fetch_data(
    "https://httpbin.org/json"
)
if data:
    print("Success!")

# Test: 404
data = fetch_data(
    "https://httpbin.org/status/404"
)

# Test: 500
data = fetch_data(
    "https://httpbin.org/status/500"
)
