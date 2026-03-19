# List comprehension
squares = [i ** 2 for i in range(10)]
print(squares)

# With filter
evens = [i for i in range(20) if i % 2 == 0]
print(evens)

# Dict comprehension
names = ["Alice", "Bob", "Charlie"]
lengths = {n: len(n) for n in names}
print(lengths)

# Set comprehension
text = "hello world"
unique = {c for c in text if c != " "}
print(unique)
