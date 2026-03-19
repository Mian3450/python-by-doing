# break — exit loop early
names = ["Alice", "Bob", "Charlie", "Diana"]
target = "Charlie"

for name in names:
    if name == target:
        print(f"Found {target}!")
        break
    print(f"Checked {name}...")

# continue — skip this iteration
numbers = [1, -2, 3, -4, 5, -6]
total = 0

for n in numbers:
    if n < 0:
        continue
    total += n

print(f"Sum of positives: {total}")
