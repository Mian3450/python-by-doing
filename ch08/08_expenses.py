# Mini-project: Expense Tracker
import csv
from pathlib import Path
from datetime import date

FILE = Path("expenses.csv")
FIELDS = [
    "date", "category",
    "amount", "description",
]


def ensure_file():
    """Create CSV with headers
    if it doesn't exist."""
    if not FILE.exists():
        with open(
            FILE, "w",
            encoding="utf-8",
            newline="",
        ) as f:
            writer = csv.DictWriter(
                f, fieldnames=FIELDS
            )
            writer.writeheader()


def add_expense(
    category, amount, desc
):
    """Append one expense."""
    with open(
        FILE, "a",
        encoding="utf-8",
        newline="",
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=FIELDS
        )
        writer.writerow({
            "date": date.today(),
            "category": category,
            "amount": f"{amount:.2f}",
            "description": desc,
        })


def view_all():
    """Print all expenses."""
    with open(
        FILE, encoding="utf-8"
    ) as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(
                f"{row['date']} "
                f"{row['category']:<12}"
                f"${row['amount']:>8}"
                f"  {row['description']}"
            )


def summary():
    """Total spending per category."""
    totals = {}
    with open(
        FILE, encoding="utf-8"
    ) as f:
        reader = csv.DictReader(f)
        for row in reader:
            cat = row["category"]
            amt = float(row["amount"])
            totals[cat] = (
                totals.get(cat, 0)
                + amt
            )

    print("\n--- Summary ---")
    grand = 0
    for cat, total in sorted(
        totals.items()
    ):
        print(
            f"{cat:<12} ${total:>8.2f}"
        )
        grand += total
    print(
        f"{'TOTAL':<12} ${grand:>8.2f}"
    )


# --- Demo ---
ensure_file()
add_expense(
    "Food", 12.50, "Lunch"
)
add_expense(
    "Transport", 2.75, "Bus fare"
)
add_expense(
    "Food", 8.00, "Coffee & snack"
)
add_expense(
    "Books", 15.99, "Python book"
)

view_all()
summary()
