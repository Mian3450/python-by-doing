# Exercise 2: Date Calculator
from datetime import datetime, date

DAYS = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday",
    "Saturday", "Sunday",
]


def date_info(date_str):
    """Analyze a date string."""
    try:
        d = datetime.strptime(
            date_str, "%Y-%m-%d"
        ).date()
    except ValueError:
        print("Use YYYY-MM-DD format")
        return

    day_name = DAYS[d.weekday()]
    diff = date.today() - d
    days = diff.days

    print(f"Date: {d}")
    print(f"Day: {day_name}")
    if days > 0:
        print(f"{days} days ago")
    elif days < 0:
        print(f"{-days} days from now")
    else:
        print("That's today!")


# Demo
date_info("2000-01-01")
print()
date_info("2026-12-25")
