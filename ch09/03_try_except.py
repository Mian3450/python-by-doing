# try/except basics


# --- Specific exception ---
try:
    age = int("twenty")
except ValueError:
    print("Not a valid number!")


# --- Using 'as' keyword ---
try:
    num = int("abc")
except ValueError as e:
    print(f"Error: {e}")


# --- Multiple except blocks ---
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Can't divide by zero")
        return None
    except TypeError as e:
        print(f"Wrong types: {e}")
        return None


print(safe_divide(10, 0))
print(safe_divide(10, "two"))
print(safe_divide(10, 3))


# --- Safe user input pattern ---
def get_number(prompt):
    """Keep asking until valid."""
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Enter a number.")
