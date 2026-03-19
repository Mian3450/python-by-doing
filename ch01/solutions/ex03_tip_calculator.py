bill = float(input("Bill amount: $"))
pct = float(input("Tip percentage: "))
tip = bill * pct / 100
total = bill + tip
print(f"Tip: ${tip:.2f}")
print(f"Total: ${total:.2f}")
