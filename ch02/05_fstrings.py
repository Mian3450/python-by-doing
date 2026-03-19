# Basic f-string
name = "Alice"
age = 30
print(f"{name} is {age} years old")

# Expressions inside braces
price = 49.99
tax = 0.08
print(f"Total: ${price * (1 + tax):.2f}")

# Format specs
pi = 3.14159265
print(f"{pi:.2f}")     # 3.14
print(f"{pi:.4f}")     # 3.1416

big = 1234567
print(f"{big:,}")       # 1,234,567

# Alignment
name = "Coffee"
price = 4.5
print(f"{name:<15} ${price:>6.2f}")
print(f"{'Muffin':<15} ${3.25:>6.2f}")

# Debug trick
x = 42
print(f"{x = }")
