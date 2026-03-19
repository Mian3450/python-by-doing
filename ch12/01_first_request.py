# Your first API call
import requests

url = "https://httpbin.org/json"
response = requests.get(
    url, timeout=10
)

print(f"Status: {response.status_code}")
data = response.json()

title = data["slideshow"]["title"]
print(f"Title: {title}")

# Pretty print the response
import json
print(json.dumps(data, indent=2))
