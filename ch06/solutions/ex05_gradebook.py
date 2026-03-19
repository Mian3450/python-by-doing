students = [
    {"name": "Alice", "scores": [92, 88, 95]},
    {"name": "Bob", "scores": [78, 82, 80]},
    {"name": "Charlie", "scores": [95, 90, 88]},
    {"name": "Diana", "scores": [65, 70, 72]},
]

# Averages
averages = {}
for s in students:
    avg = sum(s["scores"]) / len(s["scores"])
    averages[s["name"]] = avg

# Highest average
best = max(averages, key=averages.get)
print(f"Best avg: {best} ({averages[best]:.1f})")

# Lowest single score
lowest = float("inf")
lowest_name = ""
for s in students:
    m = min(s["scores"])
    if m < lowest:
        lowest = m
        lowest_name = s["name"]
print(f"Lowest: {lowest_name} ({lowest})")

# Above class average
class_avg = sum(averages.values()) / len(averages)
print(f"\nClass average: {class_avg:.1f}")
for name, avg in averages.items():
    if avg > class_avg:
        print(f"  {name}: {avg:.1f}")
