# Exercise 5: Directory Report
from pathlib import Path


def human_size(size_bytes):
    """Convert bytes to KB/MB/GB."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 ** 2:
        kb = size_bytes / 1024
        return f"{kb:.1f} KB"
    elif size_bytes < 1024 ** 3:
        mb = size_bytes / 1024 ** 2
        return f"{mb:.1f} MB"
    else:
        gb = size_bytes / 1024 ** 3
        return f"{gb:.1f} GB"


def dir_report(directory):
    """List files sorted by size."""
    d = Path(directory)
    if not d.is_dir():
        print(f"Not a directory: {d}")
        return

    files = []
    for f in d.glob("*"):
        if f.is_file():
            size = f.stat().st_size
            files.append((f.name, size))

    # Sort by size, largest first
    files.sort(
        key=lambda x: x[1],
        reverse=True,
    )

    print(f"Files in {d}/:")
    for name, size in files:
        hs = human_size(size)
        print(f"  {name:<25}{hs:>10}")
    print(f"\n{len(files)} file(s)")


# Test
dir_report("sample_data")
