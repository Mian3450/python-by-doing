# Reading files with context managers
from pathlib import Path

data = Path("sample_data")

# 1. Read entire file
with open(
    data / "names.txt",
    encoding="utf-8",
) as f:
    content = f.read()
print("--- Full read ---")
print(content)

# 2. Read into list of lines
with open(
    data / "names.txt",
    encoding="utf-8",
) as f:
    lines = f.readlines()
print("--- readlines ---")
print(lines)

# 3. Line by line (best for big files)
print("--- Line by line ---")
with open(
    data / "names.txt",
    encoding="utf-8",
) as f:
    for line in f:
        print(line.strip())

# 4. Clean list comprehension
with open(
    data / "names.txt",
    encoding="utf-8",
) as f:
    names = [
        line.strip()
        for line in f
        if line.strip()
    ]
print(f"\nNames: {names}")
