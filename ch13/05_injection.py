# SQL Injection demo
# DO NOT use the WRONG way in real code!
import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY,
        name TEXT,
        role TEXT
    )
""")
cur.execute(
    "INSERT INTO users (name, role) "
    "VALUES ('Alice', 'admin')"
)
conn.commit()

# --- WRONG: string formatting ---
# If user_input = "'; DROP TABLE..."
# this becomes dangerous SQL
user_input = "Alice"
# BAD: cur.execute(
#     f"SELECT * FROM users "
#     f"WHERE name = '{user_input}'"
# )

# --- RIGHT: parameterized ---
cur.execute("""
    SELECT * FROM users
    WHERE name = ?
""", (user_input,))
row = cur.fetchone()
print(f"Found: {row}")

# Even malicious input is safe:
evil = "'; DROP TABLE users; --"
cur.execute("""
    SELECT * FROM users
    WHERE name = ?
""", (evil,))
row = cur.fetchone()
print(f"Evil query: {row}")
# None — no match, no damage

conn.close()
