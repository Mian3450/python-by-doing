# Task Manager project
import sqlite3
from datetime import datetime

DB = "tasks.db"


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
                done INTEGER DEFAULT 0,
                created TEXT
            )
        """)


def add_task(title):
    now = datetime.now().strftime(
        "%Y-%m-%d %H:%M"
    )
    with get_db() as conn:
        conn.execute("""
            INSERT INTO tasks
            (title, created)
            VALUES (?, ?)
        """, (title, now))
    print(f"Added: {title}")


def list_tasks(show_done=False):
    with get_db() as conn:
        if show_done:
            sql = (
                "SELECT * FROM tasks "
                "ORDER BY created"
            )
        else:
            sql = (
                "SELECT * FROM tasks "
                "WHERE done = 0 "
                "ORDER BY created"
            )
        rows = conn.execute(
            sql
        ).fetchall()

    if not rows:
        print("No tasks!")
        return
    for r in rows:
        mark = (
            "x" if r["done"] else " "
        )
        print(
            f"  [{mark}] {r['id']}. "
            f"{r['title']}"
        )


def complete_task(task_id):
    with get_db() as conn:
        conn.execute("""
            UPDATE tasks SET done = 1
            WHERE id = ?
        """, (task_id,))
    print(f"Task {task_id} done!")


def delete_task(task_id):
    with get_db() as conn:
        conn.execute("""
            DELETE FROM tasks
            WHERE id = ?
        """, (task_id,))
    print(f"Task {task_id} deleted")


# Demo
if __name__ == "__main__":
    setup()
    add_task("Learn SQLite")
    add_task("Build a project")
    add_task("Write tests")
    print("\n--- Pending ---")
    list_tasks()
    complete_task(1)
    print("\n--- After completing ---")
    list_tasks()
    print("\n--- All tasks ---")
    list_tasks(show_done=True)
