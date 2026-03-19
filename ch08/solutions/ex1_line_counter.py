# Exercise 1: Line Counter


def count_file(path):
    """Count lines, words, chars."""
    lines = 0
    words = 0
    chars = 0
    with open(
        path, encoding="utf-8"
    ) as f:
        for line in f:
            lines += 1
            words += len(line.split())
            chars += len(line)
    return {
        "lines": lines,
        "words": words,
        "characters": chars,
    }


# Test
from pathlib import Path

test = Path("sample_data/names.txt")
if test.exists():
    stats = count_file(test)
    for k, v in stats.items():
        print(f"  {k}: {v}")
else:
    print(f"{test} not found")
