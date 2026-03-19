# Breaking long strings for readability

# Implicit concatenation (no + needed)
message = (
    "Hello, this is a very "
    "long message that we "
    "split across lines."
)
print(message)

# With f-strings: each piece needs f
name = "Alice"
balance = 1234.56
msg = (
    f"Hello, {name}. "
    f"Balance: ${balance:,.2f}. "
    f"Thank you!"
)
print(msg)

# Multiline with triple quotes
report = f"""Sales Report
{'=' * 30}
Total: ${1234.56:,.2f}
Items: {42}
"""
print(report)
