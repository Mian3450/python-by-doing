# Exercise 3: Find & Replace in File
from pathlib import Path


def find_replace(path, old, new):
    """Replace old with new in file.
    Writes to path_modified.ext"""
    p = Path(path)
    if not p.exists():
        print(f"Not found: {p}")
        return

    content = p.read_text(
        encoding="utf-8"
    )
    count = content.count(old)
    modified = content.replace(
        old, new
    )

    out_name = (
        f"{p.stem}_modified{p.suffix}"
    )
    out_path = p.parent / out_name
    out_path.write_text(
        modified, encoding="utf-8"
    )
    print(
        f"Replaced {count} occurrence(s)"
    )
    print(f"Output: {out_path}")


# Test: create a sample file first
sample = Path("test_replace.txt")
sample.write_text(
    "Hello world.\n"
    "The world is big.\n"
    "Hello again!\n",
    encoding="utf-8",
)
find_replace(sample, "Hello", "Hi")
