# Exercise 4: CSV to Database Migration
import csv
import sqlite3
from pathlib import Path

# Create sample CSV
csv_path = Path("expenses_sample.csv")
csv_path.write_text(
    "date,category,amount,description\n"
    "2026-03-01,Food,12.50,Lunch\n"
    "2026-03-02,Transport,2.75,Bus\n"
    "2026-03-15,Food,8.00,Coffee\n"
    "2026-03-20,Books,15.99,Python\n",
    encoding="utf-8",
)

# Import into SQLite
conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row

conn.execute("""
    CREATE TABLE expenses (
        id INTEGER PRIMARY KEY,
        date TEXT,
        category TEXT,
        amount REAL,
        description TEXT
    )
""")

with open(
    csv_path, encoding="utf-8"
) as f:
    reader = csv.DictReader(f)
    for row in reader:
        conn.execute("""
            INSERT INTO expenses
            (date, category,
             amount, description)
            VALUES (?, ?, ?, ?)
        """, (
            row["date"],
            row["category"],
            float(row["amount"]),
            row["description"],
        ))
conn.commit()

# Query: total by category
print("--- By Category (SQL) ---")
rows = conn.execute("""
    SELECT category,
           SUM(amount) as total
    FROM expenses
    GROUP BY category
    ORDER BY total DESC
""").fetchall()
for r in rows:
    print(
        f"  {r['category']:<12}"
        f"${r['total']:.2f}"
    )

# Query: March spending
rows = conn.execute("""
    SELECT SUM(amount) as total
    FROM expenses
    WHERE date LIKE '2026-03%'
""").fetchall()
print(
    f"\nMarch total: "
    f"${rows[0]['total']:.2f}"
)

conn.close()
