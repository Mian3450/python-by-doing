# Exercise 6: Error Logger Decorator
import functools
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("error_log.txt")


def log_errors(func):
    """Decorator: log exceptions
    to file, then re-raise."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            ts = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
            err_type = type(e).__name__
            msg = (
                f"{ts} | {func.__name__}"
                f"({args}, {kwargs})"
                f" | {err_type}: {e}\n"
            )
            with open(
                LOG_FILE, "a",
                encoding="utf-8",
            ) as f:
                f.write(msg)
            raise

    return wrapper


# --- Test functions ---
@log_errors
def divide(a, b):
    return a / b


@log_errors
def parse_int(text):
    return int(text)


@log_errors
def get_item(lst, idx):
    return lst[idx]


# Run tests — each logs on failure
tests = [
    lambda: divide(10, 0),
    lambda: parse_int("abc"),
    lambda: get_item([1, 2], 5),
    lambda: divide(10, 2),
]

for test in tests:
    try:
        result = test()
        print(f"OK: {result}")
    except Exception as e:
        name = type(e).__name__
        print(f"CAUGHT: {name}: {e}")

# Show log file
print(f"\n--- {LOG_FILE} ---")
if LOG_FILE.exists():
    print(
        LOG_FILE.read_text(
            encoding="utf-8"
        )
    )
