# Querying data with SELECT
import sqlite3

conn = sqlite3.connect("books.db")
conn.row_factory = sqlite3.Row
cur = conn.cursor()

# All books
print("--- All Books ---")
cur.execute("SELECT * FROM books")
for row in cur.fetchall():
    print(
        f"  {row['title']} "
        f"({row['year']})"
    )

# Filter: rating > 4.5
print("\n--- Rating > 4.5 ---")
cur.execute("""
    SELECT title, rating FROM books
    WHERE rating > ?
    ORDER BY rating DESC
""", (4.5,))
for row in cur.fetchall():
    print(
        f"  {row['title']}: "
        f"{row['rating']}"
    )

# Search by title
print("\n--- Search: python ---")
cur.execute("""
    SELECT title FROM books
    WHERE title LIKE ?
""", ("%python%",))
for row in cur.fetchall():
    print(f"  {row['title']}")

# Count and average
cur.execute(
    "SELECT COUNT(*) FROM books"
)
count = cur.fetchone()[0]
cur.execute(
    "SELECT AVG(rating) FROM books"
)
avg = cur.fetchone()[0]
print(f"\n{count} books, avg {avg:.2f}")

conn.close()
