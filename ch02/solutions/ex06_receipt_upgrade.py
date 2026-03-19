TAX_RATE = 0.08

n1 = input("Item 1 name: ")
p1 = float(input("  Price: $"))
q1 = int(input("  Quantity: "))

n2 = input("Item 2 name: ")
p2 = float(input("  Price: $"))
q2 = int(input("  Quantity: "))

n3 = input("Item 3 name: ")
p3 = float(input("  Price: $"))
q3 = int(input("  Quantity: "))

line1 = p1 * q1
line2 = p2 * q2
line3 = p3 * q3
subtotal = line1 + line2 + line3
tax = subtotal * TAX_RATE
total = subtotal + tax

print()
w = 38
print("=" * w)
print(
    f"{n1:<15} {q1:>3} x "
    f"${p1:>7.2f} ${line1:>8.2f}"
)
print(
    f"{n2:<15} {q2:>3} x "
    f"${p2:>7.2f} ${line2:>8.2f}"
)
print(
    f"{n3:<15} {q3:>3} x "
    f"${p3:>7.2f} ${line3:>8.2f}"
)
print("-" * w)
print(f"{'Subtotal':<25} ${subtotal:>10,.2f}")
print(f"{'Tax (8%)':<25} ${tax:>10,.2f}")
print("=" * w)
print(f"{'TOTAL':<25} ${total:>10,.2f}")
