# Multiplication table
for row in range(1, 6):
    for col in range(1, 6):
        product = row * col
        print(f"{product:>4}", end="")
    print()

print()

# Star pyramid
rows = 5
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    stars = "*" * (2 * i - 1)
    print(spaces + stars)
