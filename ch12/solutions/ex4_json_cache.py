# Exercise 4: JSON File Cache
import json
import time
from pathlib import Path
import requests

CACHE_DIR = Path("cache")
MAX_AGE = 3600  # 1 hour in seconds


def cached_fetch(url, cache_name):
    """Fetch URL, cache to JSON file.
    Use cache if < 1 hour old."""
    CACHE_DIR.mkdir(exist_ok=True)
    cache_file = (
        CACHE_DIR / f"{cache_name}.json"
    )

    # Check cache
    if cache_file.exists():
        cached = json.loads(
            cache_file.read_text(
                encoding="utf-8"
            )
        )
        age = time.time() - cached["ts"]
        if age < MAX_AGE:
            print(
                f"Cache hit ({age:.0f}s "
                f"old)"
            )
            return cached["data"]
        print("Cache expired")

    # Fetch fresh
    print(f"Fetching: {url}")
    resp = requests.get(
        url, timeout=10
    )
    resp.raise_for_status()
    data = resp.json()

    # Save to cache
    cache_data = {
        "ts": time.time(),
        "url": url,
        "data": data,
    }
    cache_file.write_text(
        json.dumps(cache_data, indent=2),
        encoding="utf-8",
    )
    return data


# Test
data = cached_fetch(
    "https://httpbin.org/json",
    "httpbin_test",
)
print(f"Got: {type(data)}")

# Second call uses cache
data = cached_fetch(
    "https://httpbin.org/json",
    "httpbin_test",
)
