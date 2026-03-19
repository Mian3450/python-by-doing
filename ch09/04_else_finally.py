# try/except/else/finally

# --- Full try block ---
filename = "test_data.txt"

# Create a test file first
with open(filename, "w") as f:
    f.write("Hello from test file!\n")

try:
    f = open(
        filename, encoding="utf-8"
    )
    content = f.read()
except FileNotFoundError:
    print("File not found!")
else:
    # Only runs if no exception
    print(f"Read {len(content)} chars")
    print(f"Content: {content.strip()}")
finally:
    # Always runs
    print("Cleanup complete")


# --- Practical: safe file process ---
def process_file(path):
    """Read and process a file safely."""
    try:
        with open(
            path, encoding="utf-8"
        ) as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Missing: {path}")
        return None
    else:
        # Process only on success
        cleaned = [
            l.strip() for l in lines
        ]
        return cleaned
    finally:
        print(f"Done with: {path}")


result = process_file(filename)
print(f"Lines: {result}")

result = process_file("nope.txt")
print(f"Result: {result}")
