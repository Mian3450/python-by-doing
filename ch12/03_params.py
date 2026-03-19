# Query parameters and headers
import requests

# --- Query parameters ---
url = "https://httpbin.org/get"
params = {
    "search": "python",
    "limit": 5,
}
resp = requests.get(
    url, params=params, timeout=10
)
print("Args received by server:")
print(resp.json()["args"])

# --- Custom headers ---
headers = {
    "Accept": "application/json",
    "User-Agent": "MyApp/1.0",
}
resp = requests.get(
    "https://httpbin.org/headers",
    headers=headers,
    timeout=10,
)
print("\nHeaders sent:")
sent = resp.json()["headers"]
for k, v in sent.items():
    print(f"  {k}: {v}")
