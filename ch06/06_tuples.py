# Creating tuples
point = (3, 4)
rgb = (255, 128, 0)
single = (42,)  # comma needed!

# Unpacking
x, y = point
print(f"x={x}, y={y}")

# Tuples as dict keys
locations: dict[tuple[float, float], str] = {}
locations[(40.7, -74.0)] = "New York"
locations[(51.5, -0.1)] = "London"

for coord, city in locations.items():
    print(f"{coord}: {city}")
