# Common exception types gallery

# Each example is in a try/except
# so the script keeps running.

# --- NameError ---
try:
    print(username)
except NameError as e:
    print(f"NameError: {e}")

# --- TypeError ---
try:
    result = "age: " + 25
except TypeError as e:
    print(f"TypeError: {e}")

# --- ValueError ---
try:
    num = int("hello")
except ValueError as e:
    print(f"ValueError: {e}")

# --- KeyError ---
try:
    user = {"name": "Alice"}
    print(user["email"])
except KeyError as e:
    print(f"KeyError: {e}")

# --- IndexError ---
try:
    items = [1, 2, 3]
    print(items[5])
except IndexError as e:
    print(f"IndexError: {e}")

# --- ZeroDivisionError ---
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"ZeroDivision: {e}")

# --- AttributeError ---
try:
    x = 42
    x.append(3)
except AttributeError as e:
    print(f"AttributeError: {e}")

# --- FileNotFoundError ---
try:
    with open("nope.txt") as f:
        f.read()
except FileNotFoundError as e:
    print(f"FileNotFound: {e}")
