# datetime module usage
from datetime import (
    date, datetime, timedelta,
)

# Today's date
today = date.today()
print(f"Today: {today}")

# Current time
now = datetime.now()
fmt = now.strftime("%H:%M:%S")
print(f"Time: {fmt}")

# Date arithmetic
week_ago = today - timedelta(days=7)
print(f"A week ago: {week_ago}")

future = today + timedelta(days=30)
print(f"In 30 days: {future}")

# Parse a date string
bday = datetime.strptime(
    "1990-06-15", "%Y-%m-%d"
)
print(
    bday.strftime("%B %d, %Y")
)  # June 15, 1990

# Days between dates
diff = date.today() - bday.date()
print(f"Days since: {diff.days}")
