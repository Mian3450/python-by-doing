# Debug Challenge: find and fix 3 bugs
# Use breakpoint() or print debugging.


def avg(numbers):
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

# Bug 1: Carol has empty list -> ZeroDivisionError
# Bug 2: 'averge' is a typo -> NameError
# Bug 3: (hidden) — fix bugs 1&2 first
for name, nums in scores.items():
    average = avg(nums)
    letter = grade(averge)
    print(f"{name}: {letter}")
