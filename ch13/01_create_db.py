# Creating a database and table
import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS
    books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        rating REAL
    )
""")

conn.commit()
conn.close()
print("Database created: books.db")
