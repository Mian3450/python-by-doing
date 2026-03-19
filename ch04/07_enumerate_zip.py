# enumerate — index + value
fruits = ["apple", "banana", "cherry"]
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# enumerate with start=1
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")

# zip — parallel iteration
names = ["Alice", "Bob", "Charlie"]
scores = [92, 85, 78]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
