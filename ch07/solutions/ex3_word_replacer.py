# Exercise 3: Case-preserving word replacer
import re


def replace_word(text, old, new):
    """Replace word, preserving case."""

    def match_case(original, replacement):
        if original.isupper():
            return replacement.upper()
        if original.islower():
            return replacement.lower()
        if original[0].isupper():
            return (
                replacement[0].upper()
                + replacement[1:]
            )
        return replacement.lower()

    pattern = re.compile(
        re.escape(old), re.IGNORECASE
    )

    def replacer(m):
        return match_case(
            m.group(), new
        )

    return pattern.sub(replacer, text)


# Tests
tests = [
    ("Cat cat CAT", "cat", "dog"),
    ("Hello HELLO hello", "hello", "hi"),
    (
        "Python is great. PYTHON!",
        "python",
        "rust",
    ),
]
for text, old, new in tests:
    result = replace_word(text, old, new)
    print(f"  {text}")
    print(f"  -> {result}")
    print()
