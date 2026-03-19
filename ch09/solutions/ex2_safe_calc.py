# Exercise 2: Safe Calculator


def get_number(prompt):
    while True:
        try:
            return float(
                input(prompt)
            )
        except ValueError:
            print("Enter a number.")


def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            print("Can't divide by 0")
            return None
        return a / b
    else:
        print(f"Unknown op: {op}")
        return None


def main():
    print("=== Safe Calculator ===")
    a = get_number("First number: ")
    op = input("Operator (+,-,*,/): ")
    b = get_number("Second number: ")

    result = calculate(a, op, b)
    if result is not None:
        print(f"{a} {op} {b} = {result}")


# Uncomment to run interactively:
# main()

# Demo with known values:
print(calculate(10, "+", 5))   # 15
print(calculate(10, "/", 0))   # None
print(calculate(10, "%", 3))   # None
print(calculate(10, "/", 3))   # 3.33
