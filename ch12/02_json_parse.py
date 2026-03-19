# Parsing and creating JSON
import json
from pathlib import Path

# Python -> JSON string
data = {
    "name": "Alice",
    "scores": [95, 87, 92],
    "active": True,
    "email": None,
}
text = json.dumps(data, indent=2)
print("JSON string:")
print(text)

# JSON string -> Python
raw = '{"city": "NYC", "pop": 8000}'
parsed = json.loads(raw)
print(f"\nCity: {parsed['city']}")

# Save to file
with open(
    "data.json", "w",
    encoding="utf-8",
) as f:
    json.dump(data, f, indent=2)
print("\nSaved data.json")

# Load from file
with open(
    "data.json", encoding="utf-8"
) as f:
    loaded = json.load(f)
print(f"Loaded: {loaded['name']}")
