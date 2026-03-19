# Exercise 6: Expense Tracker Extended
import csv
from pathlib import Path
from datetime import date

FILE = Path("expenses_ext.csv")
FIELDS = [
    "date", "category",
    "amount", "description",
]
BUDGETS = {
    "Food": 200.00,
    "Transport": 100.00,
    "Books": 50.00,
}


def ensure_file():
    if not FILE.exists():
        with open(
            FILE, "w",
            encoding="utf-8",
            newline="",
        ) as f:
            w = csv.DictWriter(
                f, fieldnames=FIELDS
            )
            w.writeheader()


def add(cat, amount, desc):
    with open(
        FILE, "a",
        encoding="utf-8",
        newline="",
    ) as f:
        w = csv.DictWriter(
            f, fieldnames=FIELDS
        )
        w.writerow({
            "date": date.today(),
            "category": cat,
            "amount": f"{amount:.2f}",
            "description": desc,
        })


def read_all():
    rows = []
    with open(
        FILE, encoding="utf-8"
    ) as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows


def monthly_report(year, month):
    """Show expenses for a month."""
    prefix = f"{year}-{month:02d}"
    rows = read_all()
    total = 0
    print(f"\n--- {prefix} ---")
    for r in rows:
        if r["date"].startswith(prefix):
            amt = float(r["amount"])
            total += amt
            print(
                f"  {r['date']} "
                f"{r['category']:<10}"
                f"${amt:>7.2f}"
            )
    print(f"  Month total: ${total:.2f}")


def export_summary(out_path):
    """Export formatted summary."""
    rows = read_all()
    totals = {}
    for r in rows:
        cat = r["category"]
        amt = float(r["amount"])
        totals[cat] = (
            totals.get(cat, 0) + amt
        )

    lines = ["Expense Summary", "=" * 30]
    grand = 0
    for cat, t in sorted(
        totals.items()
    ):
        lines.append(
            f"{cat:<12} ${t:>8.2f}"
        )
        grand += t
    lines.append("-" * 30)
    lines.append(
        f"{'TOTAL':<12} ${grand:>8.2f}"
    )

    Path(out_path).write_text(
        "\n".join(lines),
        encoding="utf-8",
    )
    print(f"Exported to {out_path}")


def check_budgets():
    """Warn if over budget."""
    rows = read_all()
    totals = {}
    for r in rows:
        cat = r["category"]
        amt = float(r["amount"])
        totals[cat] = (
            totals.get(cat, 0) + amt
        )

    print("\n--- Budget Check ---")
    for cat, limit in BUDGETS.items():
        spent = totals.get(cat, 0)
        left = limit - spent
        if left < 0:
            print(
                f"  {cat}: OVER by "
                f"${-left:.2f}!"
            )
        else:
            print(
                f"  {cat}: ${left:.2f} "
                f"remaining"
            )


# --- Demo ---
ensure_file()
add("Food", 12.50, "Lunch")
add("Food", 195.00, "Groceries")
add("Transport", 2.75, "Bus")
add("Books", 15.99, "Python book")

monthly_report(2026, 3)
export_summary("summary.txt")
check_budgets()
