# Reading CSV with DictReader
import csv
from pathlib import Path

csv_path = (
    Path("sample_data") / "sales.csv"
)

print("--- All Sales ---")
with open(
    csv_path, encoding="utf-8"
) as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["product"]
        price = float(row["price"])
        qty = int(row["qty"])
        total = price * qty
        print(
            f"{name:<10}"
            f"${price:>5.2f} x {qty:<3}"
            f"= ${total:>7.2f}"
        )

# Totals by product
print("\n--- Totals ---")
totals = {}
with open(
    csv_path, encoding="utf-8"
) as f:
    reader = csv.DictReader(f)
    for row in reader:
        p = row["product"]
        amt = (
            float(row["price"])
            * int(row["qty"])
        )
        totals[p] = (
            totals.get(p, 0) + amt
        )

for product, total in totals.items():
    print(f"{product:<10} ${total:>8.2f}")
