# Exercise 4: CSV Merger
import csv
from pathlib import Path


def merge_csvs(path1, path2, output):
    """Merge two CSVs with same
    headers into one file."""
    # Read headers from both
    def get_headers(path):
        with open(
            path, encoding="utf-8"
        ) as f:
            reader = csv.DictReader(f)
            return reader.fieldnames

    h1 = get_headers(path1)
    h2 = get_headers(path2)

    if h1 != h2:
        print("Warning: headers differ!")
        print(f"  File 1: {h1}")
        print(f"  File 2: {h2}")
        return

    # Read all rows
    all_rows = []
    for path in [path1, path2]:
        with open(
            path, encoding="utf-8"
        ) as f:
            reader = csv.DictReader(f)
            all_rows.extend(reader)

    # Write merged
    with open(
        output, "w",
        encoding="utf-8",
        newline="",
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=h1
        )
        writer.writeheader()
        writer.writerows(all_rows)

    print(
        f"Merged {len(all_rows)} rows"
        f" -> {output}"
    )


# Test: create two sample CSVs
p1 = Path("merge_a.csv")
p2 = Path("merge_b.csv")

p1.write_text(
    "name,score\nAlice,90\nBob,85\n",
    encoding="utf-8",
)
p2.write_text(
    "name,score\nCarol,92\nDan,78\n",
    encoding="utf-8",
)

merge_csvs(p1, p2, "merged.csv")
