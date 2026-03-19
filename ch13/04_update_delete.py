# Update and Delete
import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

# Update rating
cur.execute("""
    UPDATE books SET rating = ?
    WHERE title = ?
""", (4.8, "Python Crash Course"))
print(
    f"Updated {cur.rowcount} row(s)"
)

# Delete by id
cur.execute("""
    DELETE FROM books WHERE id = ?
""", (3,))
print(
    f"Deleted {cur.rowcount} row(s)"
)

conn.commit()

# Verify
cur.execute("SELECT * FROM books")
for row in cur.fetchall():
    print(f"  {row}")

conn.close()
