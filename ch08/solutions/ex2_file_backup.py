# Exercise 2: File Backup
from pathlib import Path


def backup_file(path):
    """Create a backup copy of a file.
    report.txt -> report_backup.txt"""
    p = Path(path)
    if not p.exists():
        print(f"Not found: {p}")
        return None

    backup_name = (
        f"{p.stem}_backup{p.suffix}"
    )
    backup_path = p.parent / backup_name

    content = p.read_text(
        encoding="utf-8"
    )
    backup_path.write_text(
        content, encoding="utf-8"
    )
    print(f"Backed up: {backup_path}")
    return backup_path


# Test
test = Path("sample_data/names.txt")
if test.exists():
    backup_file(test)
