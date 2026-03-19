# Writing CSV with DictWriter
import csv

sales = [
    {
        "product": "Coffee",
        "price": 4.50,
        "qty": 100,
    },
    {
        "product": "Tea",
        "price": 3.00,
        "qty": 80,
    },
    {
        "product": "Cookies",
        "price": 2.50,
        "qty": 150,
    },
]

fields = ["product", "price", "qty"]
with open(
    "output_sales.csv", "w",
    encoding="utf-8",
    newline="",
) as f:
    writer = csv.DictWriter(
        f, fieldnames=fields
    )
    writer.writeheader()
    writer.writerows(sales)

print("Wrote output_sales.csv")

# Verify by reading back
with open(
    "output_sales.csv",
    encoding="utf-8",
) as f:
    print(f.read())
