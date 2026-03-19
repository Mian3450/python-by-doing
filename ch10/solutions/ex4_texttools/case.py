# texttools/case.py


def to_upper(text):
    return text.upper()


def to_lower(text):
    return text.lower()


def to_title(text):
    return text.title()


def to_snake(text):
    """Convert to snake_case."""
    return (
        text.lower()
        .strip()
        .replace(" ", "_")
    )
