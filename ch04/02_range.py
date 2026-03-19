# range(stop) — 0 to stop-1
for i in range(4):
    print(i)

# range(start, stop)
for i in range(1, 6):
    print(i)

# range(start, stop, step)
for i in range(0, 20, 5):
    print(i)

# Counting backwards
for i in range(10, 0, -1):
    print(i)

# Sum of 1 to 100
total = 0
for i in range(1, 101):
    total += i
print(f"Sum of 1-100: {total}")
