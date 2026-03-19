TAX_RATE = 0.08

item1 = "Coffee"
price1 = 4.50
item2 = "Muffin"
price2 = 3.25
item3 = "Juice"
price3 = 5.75

subtotal = price1 + price2 + price3
tax = subtotal * TAX_RATE
total = subtotal + tax

print("=" * 30)
print(f"{'RECEIPT':^30}")
print("=" * 30)
print(f"{item1:<20} ${price1:>6.2f}")
print(f"{item2:<20} ${price2:>6.2f}")
print(f"{item3:<20} ${price3:>6.2f}")
print("-" * 30)
print(f"{'Subtotal':<20} ${subtotal:>6.2f}")
print(f"{'Tax (8%)':<20} ${tax:>6.2f}")
print("=" * 30)
print(f"{'TOTAL':<20} ${total:>6.2f}")
