# List of dicts — very common pattern
students = [
    {"name": "Alice", "grade": 92},
    {"name": "Bob", "grade": 85},
    {"name": "Charlie", "grade": 78},
]

best = max(
    students, key=lambda s: s["grade"]
)
print(f"Top: {best['name']}")

total = sum(s["grade"] for s in students)
avg = total / len(students)
print(f"Average: {avg:.1f}")
