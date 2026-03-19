# 03_edge_cases.py
# Testing edge cases
# Run with: pytest 03_edge_cases.py


def format_name(first, last):
    first = first.strip().title()
    last = last.strip().title()
    return f"{first} {last}"


def test_basic_name():
    result = format_name("john", "doe")
    assert result == "John Doe"


def test_extra_whitespace():
    result = format_name("  jane ", " smith  ")
    assert result == "Jane Smith"


def test_already_capitalized():
    result = format_name("Alice", "Wong")
    assert result == "Alice Wong"


def test_all_caps_input():
    result = format_name("BOB", "JONES")
    assert result == "Bob Jones"


def test_mixed_case():
    result = format_name("mARy", "aNNe")
    assert result == "Mary Anne"


def test_single_character_names():
    result = format_name("j", "d")
    assert result == "J D"
