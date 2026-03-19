# Exercise 4: Custom Validation


class InvalidFormat(Exception):
    pass


class MissingAt(Exception):
    pass


class MissingDomain(Exception):
    pass


def validate_email(email):
    """Validate email, raise specific
    custom exceptions."""
    if " " in email:
        raise InvalidFormat(
            "Spaces not allowed"
        )
    if "@" not in email:
        raise MissingAt(
            "Missing @ symbol"
        )
    parts = email.split("@")
    if len(parts) != 2:
        raise InvalidFormat(
            "Multiple @ symbols"
        )
    user, domain = parts
    if not user:
        raise InvalidFormat(
            "Empty username"
        )
    if not domain or "." not in domain:
        raise MissingDomain(
            f"Invalid domain: "
            f"'{domain}'"
        )
    return True


# Test
emails = [
    "user@example.com",
    "bad email@test.com",
    "noatsign.com",
    "user@",
    "user@@double.com",
]

for email in emails:
    try:
        validate_email(email)
        print(f"  {email}: Valid")
    except (
        InvalidFormat,
        MissingAt,
        MissingDomain,
    ) as e:
        err = type(e).__name__
        print(f"  {email}: {err}: {e}")
