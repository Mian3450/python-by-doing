# Exercise 6: Task Manager Extended
import sqlite3
from datetime import datetime, date

DB = "tasks_ext.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def setup():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS
            tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                category TEXT DEFAULT '',
                priority INTEGER DEFAULT 2,
                due_date TEXT,
                done INTEGER DEFAULT 0,
                created TEXT
            )
        """)


def add(title, category="",
        priority=2, due=None):
    now = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )
    with get_db() as conn:
        conn.execute("""
            INSERT INTO tasks
            (title, category, priority,
             due_date, created)
            VALUES (?, ?, ?, ?, ?)
        """, (
            title, category,
            priority, due, now,
        ))


def list_all(show_done=False):
    with get_db() as conn:
        sql = (
            "SELECT * FROM tasks "
        )
        if not show_done:
            sql += "WHERE done = 0 "
        sql += "ORDER BY priority, created"
        rows = conn.execute(
            sql
        ).fetchall()
    for r in rows:
        mark = (
            "x" if r["done"] else " "
        )
        pri = ["!", "!!", "!!!"][
            r["priority"] - 1
        ]
        due = r["due_date"] or ""
        print(
            f"  [{mark}] {r['id']}. "
            f"{r['title']} "
            f"[{r['category']}] "
            f"{pri} {due}"
        )


def search(term):
    pattern = f"%{term}%"
    with get_db() as conn:
        rows = conn.execute("""
            SELECT * FROM tasks
            WHERE title LIKE ?
               OR category LIKE ?
        """, (
            pattern, pattern
        )).fetchall()
    for r in rows:
        print(f"  {r['id']}. {r['title']}")


def overdue():
    today = date.today().isoformat()
    with get_db() as conn:
        rows = conn.execute("""
            SELECT * FROM tasks
            WHERE done = 0
              AND due_date < ?
              AND due_date IS NOT NULL
        """, (today,)).fetchall()
    if not rows:
        print("No overdue tasks!")
        return
    print("--- Overdue ---")
    for r in rows:
        print(
            f"  {r['id']}. {r['title']}"
            f" (due {r['due_date']})"
        )


# Demo
if __name__ == "__main__":
    setup()
    add("Learn SQL", "study", 1,
        "2026-03-15")
    add("Buy groceries", "personal", 2)
    add("Deploy app", "work", 1,
        "2026-03-20")
    list_all()
    print()
    search("SQL")
    print()
    overdue()
