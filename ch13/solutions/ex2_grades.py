# Exercise 2: Student Grades
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cur = conn.cursor()

cur.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
""")
cur.execute("""
    CREATE TABLE grades (
        id INTEGER PRIMARY KEY,
        student_id INTEGER,
        subject TEXT,
        score REAL,
        FOREIGN KEY (student_id)
            REFERENCES students(id)
    )
""")

# Insert data
students = [
    (1, "Alice"), (2, "Bob"),
    (3, "Carol"),
]
cur.executemany(
    "INSERT INTO students VALUES (?,?)",
    students,
)

grades = [
    (1, "Math", 92), (1, "Eng", 88),
    (2, "Math", 75), (2, "Eng", 82),
    (3, "Math", 95), (3, "Eng", 90),
]
cur.executemany("""
    INSERT INTO grades
    (student_id, subject, score)
    VALUES (?, ?, ?)
""", grades)
conn.commit()

# Average per student
print("--- Averages ---")
cur.execute("""
    SELECT s.name, AVG(g.score) as avg
    FROM students s
    JOIN grades g
        ON s.id = g.student_id
    GROUP BY s.id
    ORDER BY avg DESC
""")
for r in cur.fetchall():
    print(f"  {r['name']}: {r['avg']:.1f}")

# Highest grade overall
cur.execute("""
    SELECT s.name, g.subject, g.score
    FROM grades g
    JOIN students s
        ON s.id = g.student_id
    ORDER BY g.score DESC LIMIT 1
""")
r = cur.fetchone()
print(
    f"\nHighest: {r['name']} "
    f"in {r['subject']} ({r['score']})"
)

conn.close()
