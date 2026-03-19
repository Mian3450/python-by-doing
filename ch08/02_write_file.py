# Writing and appending to files
from datetime import datetime

# --- Write mode ("w") ---
# Creates or OVERWRITES the file
names = ["Alice", "Bob", "Charlie"]
with open(
    "output.txt", "w",
    encoding="utf-8",
) as f:
    for name in names:
        f.write(name + "\n")
print("Wrote output.txt")

# --- Append mode ("a") ---
# Adds to end of file
def log_event(message):
    ts = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
    with open(
        "app.log", "a",
        encoding="utf-8",
    ) as f:
        f.write(f"{ts} {message}\n")

log_event("Application started")
log_event("User logged in")
print("Wrote app.log")

# --- Using print() with file= ---
with open(
    "report.txt", "w",
    encoding="utf-8",
) as f:
    print("Sales Report", file=f)
    print("=" * 20, file=f)
    print("Total: $100", file=f)
print("Wrote report.txt")
