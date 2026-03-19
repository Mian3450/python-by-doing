# Advanced f-string formatting

# Expressions inside braces
name = "Alice"
print(f"Name length: {len(name)}")
x = 10
print(f"Double: {x * 2}")

# --- Number formatting ---
pi = 3.14159265
print(f"Pi: {pi:.2f}")     # 3.14
print(f"Pi: {pi:.4f}")     # 3.1416

big = 1234567
print(f"Pop: {big:,}")     # 1,234,567

pct = 0.856
print(f"Score: {pct:.1%}") # 85.6%

# --- Alignment ---
items = [
    ("Coffee", 4.50),
    ("Sandwich", 8.99),
    ("Cookie", 2.25),
]
print("--- Receipt ---")
for item, price in items:
    print(f"{item:<12}{price:>6.2f}")

# --- Debug trick (Python 3.8+) ---
x = 42
name = "Alice"
print(f"{x=}")       # x=42
print(f"{name=}")    # name='Alice'
print(f"{x * 2=}")   # x * 2=84
