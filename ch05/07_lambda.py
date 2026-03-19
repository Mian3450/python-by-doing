# Lambda for sorting
names = ["Charlie", "alice", "Bob"]
result = sorted(
    names, key=lambda n: n.lower()
)
print(result)

# Lambda for simple transformations
numbers = [1, 2, 3, 4, 5]
doubled = list(
    map(lambda x: x * 2, numbers)
)
print(doubled)
