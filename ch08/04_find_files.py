# Finding files with pathlib.glob
from pathlib import Path

here = Path(".")

# All .py files in current directory
print("--- Python files ---")
for f in sorted(here.glob("*.py")):
    print(f"  {f.name}")

# Recursive: all .py files in subdirs
print("\n--- All .py (recursive) ---")
for f in sorted(
    here.glob("**/*.py")
):
    print(f"  {f}")

# All files in sample_data/
print("\n--- Sample data ---")
data = Path("sample_data")
if data.exists():
    for f in sorted(data.glob("*")):
        if f.is_file():
            size = f.stat().st_size
            print(
                f"  {f.name:<20}"
                f"{size:>6} bytes"
            )
