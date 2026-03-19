# pathlib: modern path handling
from pathlib import Path

# Build paths with /
data = Path("data")
fp = data / "reports" / "q1.csv"
print(f"Path: {fp}")

# Path properties
p = Path("data/reports/q1.csv")
print(f"Name:   {p.name}")    # q1.csv
print(f"Stem:   {p.stem}")    # q1
print(f"Suffix: {p.suffix}")  # .csv
print(f"Parent: {p.parent}")  # data/reports

# Checking paths
here = Path(".")
print(f"\nExists: {here.exists()}")
print(f"Is dir: {here.is_dir()}")

# Create directories
output = Path("output") / "reports"
output.mkdir(
    parents=True, exist_ok=True
)
print(f"\nCreated: {output}")

# read_text / write_text shortcuts
test = Path("output") / "test.txt"
test.write_text(
    "Hello from pathlib!",
    encoding="utf-8",
)
content = test.read_text(
    encoding="utf-8"
)
print(f"Read back: {content}")
