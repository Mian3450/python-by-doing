def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float | None:
    if b == 0:
        print("Cannot divide by zero!")
        return None
    return a / b

while True:
    print("\n=== Calculator ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Quit")

    choice = input("Choose (1-5): ")
    if choice == "5":
        print("Goodbye!")
        break

    ops = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide,
    }

    if choice not in ops:
        print("Invalid choice.")
        continue

    a = float(input("First number: "))
    b = float(input("Second number: "))
    result = ops[choice](a, b)
    if result is not None:
        print(f"Result: {result}")
