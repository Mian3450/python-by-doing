# Exercise 5: Debug Challenge — FIXED
# Bug 1: Empty list -> ZeroDivisionError
# Bug 2: Typo 'averge' -> 'average'
# Bug 3: avg([]) should return 0 or skip


def avg(numbers):
    """Calculate average safely."""
    if not numbers:  # Fix bug 1 & 3
        return 0
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)


def grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    return "F"


scores = {
    "Alice": [85, 92, 78],
    "Bob": [90, 88, 95],
    "Carol": [],
}

for name, nums in scores.items():
    average = avg(nums)
    letter = grade(average)  # Fix bug 2
    print(f"{name}: {letter} ({average:.1f})")

# Output:
# Alice: B (85.0)
# Bob: A (91.0)
# Carol: F (0.0)
