# Exercise 5: Relationships with JOIN
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row

conn.execute("""
    CREATE TABLE authors (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        country TEXT
    )
""")
conn.execute("""
    CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author_id INTEGER,
        year INTEGER,
        FOREIGN KEY (author_id)
            REFERENCES authors(id)
    )
""")

# Insert authors
authors = [
    (1, "Eric Matthes", "USA"),
    (2, "Luciano Ramalho", "Brazil"),
    (3, "David Beazley", "USA"),
]
conn.executemany(
    "INSERT INTO authors VALUES (?,?,?)",
    authors,
)

# Insert books
books = [
    ("Python Crash Course", 1, 2023),
    ("Fluent Python", 2, 2022),
    ("Python Cookbook", 3, 2013),
    ("Python Distilled", 3, 2021),
]
conn.executemany("""
    INSERT INTO books
    (title, author_id, year)
    VALUES (?, ?, ?)
""", books)
conn.commit()

# JOIN query
print("--- Books with Authors ---")
rows = conn.execute("""
    SELECT b.title, a.name, b.year
    FROM books b
    JOIN authors a
        ON b.author_id = a.id
    ORDER BY b.year DESC
""").fetchall()
for r in rows:
    print(
        f"  {r['title']}"
        f" by {r['name']}"
        f" ({r['year']})"
    )

# Books per author
print("\n--- Books per Author ---")
rows = conn.execute("""
    SELECT a.name,
           COUNT(*) as num_books
    FROM authors a
    JOIN books b
        ON a.id = b.author_id
    GROUP BY a.id
""").fetchall()
for r in rows:
    print(
        f"  {r['name']}: "
        f"{r['num_books']} book(s)"
    )

conn.close()
