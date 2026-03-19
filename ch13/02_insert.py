# Inserting data
import sqlite3

conn = sqlite3.connect("books.db")
cur = conn.cursor()

# Single insert
cur.execute("""
    INSERT INTO books
    (title, author, year, rating)
    VALUES (?, ?, ?, ?)
""", (
    "Python Crash Course",
    "Eric Matthes",
    2023, 4.7,
))

# Multiple inserts
books = [
    ("Fluent Python",
     "Luciano Ramalho", 2022, 4.6),
    ("Python Cookbook",
     "David Beazley", 2013, 4.5),
    ("Automate Boring Stuff",
     "Al Sweigart", 2019, 4.6),
]
cur.executemany("""
    INSERT INTO books
    (title, author, year, rating)
    VALUES (?, ?, ?, ?)
""", books)

conn.commit()
conn.close()
print("Inserted 4 books")
