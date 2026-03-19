# Deduplication
numbers = {1, 2, 3, 2, 1}
print(numbers)  # {1, 2, 3}

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)   # union
print(a & b)   # intersection
print(a - b)   # difference

# Common friends
alice = {"Bob", "Charlie", "Diana"}
bob = {"Charlie", "Eve", "Diana"}
print(f"Mutual: {alice & bob}")
