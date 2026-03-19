# Exercise 5: Rate Limiter
import time
import requests


class RateLimiter:
    """Limit requests per minute."""

    def __init__(self, max_per_min=10):
        self.max_per_min = max_per_min
        self.timestamps = []

    def _cleanup(self):
        """Remove timestamps > 60s."""
        now = time.time()
        self.timestamps = [
            t for t in self.timestamps
            if now - t < 60
        ]

    def get(self, url, **kwargs):
        """Rate-limited GET request."""
        self._cleanup()
        if len(self.timestamps) >= (
            self.max_per_min
        ):
            wait = (
                60
                - (time.time()
                   - self.timestamps[0])
            )
            if wait > 0:
                print(
                    f"Rate limit: "
                    f"sleeping {wait:.1f}s"
                )
                time.sleep(wait)
            self._cleanup()

        self.timestamps.append(
            time.time()
        )
        kwargs.setdefault(
            "timeout", 10
        )
        return requests.get(url, **kwargs)


# Demo: 3 requests/minute limit
rl = RateLimiter(max_per_min=3)
url = "https://httpbin.org/get"

for i in range(4):
    print(f"\nRequest {i + 1}:")
    resp = rl.get(url)
    print(f"  Status: {resp.status_code}")
