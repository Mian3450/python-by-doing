def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(
    a: float, b: float,
) -> float | None:
    if b == 0:
        print("Cannot divide by zero!")
        return None
    return a / b

ops = {
    "+": add, "-": subtract,
    "*": multiply, "/": divide,
}

history: list[str] = []
last_result: float | None = None

while True:
    print("\n=== Calculator ===")
    if last_result is not None:
        print(f"Last result: {last_result}")
    print("Ops: + - * /")
    print("Commands: history, undo, quit")

    cmd = input("> ").strip()

    if cmd == "quit":
        break
    elif cmd == "history":
        if not history:
            print("No history yet.")
        for entry in history:
            print(f"  {entry}")
        continue
    elif cmd == "undo":
        if history:
            removed = history.pop()
            print(f"Undid: {removed}")
            last_result = None
        else:
            print("Nothing to undo.")
        continue

    if cmd not in ops:
        print("Unknown command.")
        continue

    prompt_a = "First (enter for last): "
    a_str = input(prompt_a).strip()
    if not a_str and last_result is not None:
        a = last_result
    else:
        a = float(a_str)

    b = float(input("Second: "))
    result = ops[cmd](a, b)
    if result is not None:
        entry = f"{a} {cmd} {b} = {result}"
        history.append(entry)
        last_result = result
        print(f"= {result}")
