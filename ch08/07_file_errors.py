# Handling file errors gracefully


def safe_read(path):
    """Read file with error handling."""
    try:
        with open(
            path, encoding="utf-8"
        ) as f:
            return f.read()
    except FileNotFoundError:
        print(
            f"File not found: {path}"
        )
    except PermissionError:
        print(
            f"No permission: {path}"
        )
    except UnicodeDecodeError:
        print(
            f"Encoding error: {path}"
        )
    return None


# Test with missing file
result = safe_read("nonexistent.txt")
print(f"Result: {result}")

# Test with real file
result = safe_read(
    "sample_data/names.txt"
)
if result:
    print(f"Read {len(result)} chars")
