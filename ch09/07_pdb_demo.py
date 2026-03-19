# Debugging with pdb / breakpoint()
# Run this file and use pdb commands:
#   n = next line
#   p variable = print variable
#   c = continue
#   q = quit


def calculate_total(items):
    total = 0
    for item in items:
        # Uncomment to debug:
        # breakpoint()
        price = item["price"]
        qty = item["qty"]
        total += price * qty
    return total


items = [
    {"price": 10, "qty": 2},
    {"price": 5, "qty": 3},
    {"price": 8, "qty": 1},
]

result = calculate_total(items)
print(f"Total: ${result}")
# Expected: $43

# To debug, uncomment breakpoint()
# above and run:
#   python 07_pdb_demo.py
# Then use: p item, p total, n, c
