def add(a: int, b: int) -> int:
    return a + b

def greet(name: str) -> str:
    return f"Hello, {name}!"

def find_average(
    numbers: list[float],
) -> float:
    return sum(numbers) / len(numbers)

print(add(3, 5))
print(greet("Alice"))
print(find_average([1.0, 2.0, 3.0]))
