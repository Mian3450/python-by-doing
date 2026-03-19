TAX_RATE = 0.08

n1 = input("Item 1 name: ")
p1 = float(input("Item 1 price: $"))
n2 = input("Item 2 name: ")
p2 = float(input("Item 2 price: $"))
n3 = input("Item 3 name: ")
p3 = float(input("Item 3 price: $"))

subtotal = p1 + p2 + p3
tax = subtotal * TAX_RATE
total = subtotal + tax

print()
print("=" * 30)
print(f"{n1:<20} ${p1:>6.2f}")
print(f"{n2:<20} ${p2:>6.2f}")
print(f"{n3:<20} ${p3:>6.2f}")
print("-" * 30)
print(f"{'Subtotal':<20} ${subtotal:>6.2f}")
print(f"{'Tax (8%)':<20} ${tax:>6.2f}")
print("=" * 30)
print(f"{'TOTAL':<20} ${total:>6.2f}")
