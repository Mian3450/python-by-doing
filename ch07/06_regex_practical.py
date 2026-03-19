# Practical regex: parsing and validation
import re

# --- Parsing a log line ---
log = (
    "2024-01-15 09:30:22 "
    "ERROR: Connection timeout"
)

pattern = (
    r"(\d{4}-\d{2}-\d{2}) "
    r"(\d{2}:\d{2}:\d{2}) "
    r"(\w+): (.+)"
)
match = re.search(pattern, log)
if match:
    date = match.group(1)
    time = match.group(2)
    level = match.group(3)
    msg = match.group(4)
    print(f"{level} on {date}: {msg}")

# --- Simple email validation ---
def is_valid_email(email):
    pattern = (
        r"^[a-zA-Z0-9._%+-]+"
        r"@[a-zA-Z0-9.-]+"
        r"\.[a-zA-Z]{2,}$"
    )
    return bool(
        re.match(pattern, email)
    )

tests = [
    "user@example.com",
    "bad@",
    "no spaces@mail.com",
    "a@b.co",
]
for email in tests:
    result = is_valid_email(email)
    print(f"{email:<25} {result}")
