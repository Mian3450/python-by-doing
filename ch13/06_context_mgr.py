# Context managers for databases
import sqlite3


def demo_context_manager():
    # Auto-commits and closes
    with sqlite3.connect(
        ":memory:"
    ) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("""
            CREATE TABLE items (
                id INTEGER PRIMARY KEY,
                name TEXT,
                price REAL
            )
        """)
        conn.execute("""
            INSERT INTO items
            (name, price)
            VALUES (?, ?)
        """, ("Coffee", 4.50))
        conn.execute("""
            INSERT INTO items
            (name, price)
            VALUES (?, ?)
        """, ("Tea", 3.00))

        # Query with dict-like access
        rows = conn.execute(
            "SELECT * FROM items"
        ).fetchall()
        for row in rows:
            print(
                f"  {row['name']}: "
                f"${row['price']:.2f}"
            )


demo_context_manager()
