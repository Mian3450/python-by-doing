# Exercise 1: Movie Database
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("""
    CREATE TABLE movies (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        genre TEXT,
        year INTEGER,
        rating REAL
    )
""")

movies = [
    ("The Matrix", "Sci-Fi",
     1999, 8.7),
    ("Inception", "Sci-Fi",
     2010, 8.8),
    ("The Godfather", "Drama",
     1972, 9.2),
    ("Pulp Fiction", "Crime",
     1994, 8.9),
    ("Interstellar", "Sci-Fi",
     2014, 8.7),
]
cur.executemany("""
    INSERT INTO movies
    (title, genre, year, rating)
    VALUES (?, ?, ?, ?)
""", movies)
conn.commit()

# Query by genre
print("--- Sci-Fi ---")
cur.execute("""
    SELECT title, year FROM movies
    WHERE genre = ?
    ORDER BY year
""", ("Sci-Fi",))
for r in cur.fetchall():
    print(f"  {r['title']} ({r['year']})")

# Query by year range
print("\n--- After 2000 ---")
cur.execute("""
    SELECT title, rating FROM movies
    WHERE year > 2000
    ORDER BY rating DESC
""")
for r in cur.fetchall():
    print(
        f"  {r['title']}: {r['rating']}"
    )

conn.close()
