# Exercise 2: Email Validator
import re


def check_email_simple(email):
    """Validate email with string methods."""
    if " " in email:
        return False
    if "@" not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    user, domain = parts
    if not user or not domain:
        return False
    if "." not in domain:
        return False
    # Check something after last dot
    after_dot = domain.rsplit(".", 1)[1]
    if len(after_dot) < 2:
        return False
    return True


def check_email_regex(email):
    """Validate email with regex."""
    pattern = (
        r"^[a-zA-Z0-9._%+-]+"
        r"@[a-zA-Z0-9.-]+"
        r"\.[a-zA-Z]{2,}$"
    )
    return bool(re.match(pattern, email))


# Tests
tests = [
    "user@site.com",
    "bad@",
    "no spaces@mail.com",
    "a@b.co",
    "@no-user.com",
    "double@@at.com",
]
print(f"{'Email':<25} Simple Regex")
print("-" * 45)
for email in tests:
    s = check_email_simple(email)
    r = check_email_regex(email)
    print(f"{email:<25} {s!s:<7}{r}")
