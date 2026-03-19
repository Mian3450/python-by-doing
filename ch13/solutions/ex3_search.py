# Exercise 3: Simple Search Engine
import sqlite3


def create_db():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE articles (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            body TEXT
        )
    """)
    articles = [
        ("Learn Python Basics",
         "Python is great for "
         "beginners."),
        ("Web Development Guide",
         "Build websites with "
         "Flask and Django."),
        ("Data Science with Python",
         "Use pandas and numpy "
         "for analysis."),
        ("JavaScript Essentials",
         "Learn JS for frontend "
         "development."),
    ]
    conn.executemany("""
        INSERT INTO articles
        (title, body) VALUES (?, ?)
    """, articles)
    conn.commit()
    return conn


def search(conn, term):
    """Search title and body."""
    pattern = f"%{term}%"
    rows = conn.execute("""
        SELECT title, body
        FROM articles
        WHERE title LIKE ?
           OR body LIKE ?
    """, (pattern, pattern)).fetchall()
    return rows


# Demo
conn = create_db()
for term in ["python", "web", "data"]:
    results = search(conn, term)
    print(f"'{term}': {len(results)}")
    for r in results:
        print(f"  {r['title']}")
    print()
conn.close()
