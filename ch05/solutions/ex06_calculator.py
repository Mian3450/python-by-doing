def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(
    a: float, b: float
) -> float | None:
    if b == 0:
        print("Cannot divide by zero!")
        return None
    return a / b

ops = {
    "1": ("Add", add),
    "2": ("Subtract", subtract),
    "3": ("Multiply", multiply),
    "4": ("Divide", divide),
}

while True:
    print("\n=== Calculator ===")
    for k, (name, _) in ops.items():
        print(f"{k}. {name}")
    print("5. Quit")

    choice = input("Choose: ")
    if choice == "5":
        break
    if choice not in ops:
        print("Invalid.")
        continue

    a = float(input("First: "))
    b = float(input("Second: "))
    _, fn = ops[choice]
    result = fn(a, b)
    if result is not None:
        print(f"= {result}")
