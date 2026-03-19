# Exercise 1: Title Case Fixer
# .title() breaks on apostrophes:
# "mcdonald's" -> "Mcdonald'S" (wrong)


def fix_title(text):
    """Capitalize first letter of each word.
    Don't capitalize after apostrophes."""
    words = text.split()
    result = []
    for word in words:
        if "'" in word:
            # Capitalize only first char
            fixed = word[0].upper()
            fixed += word[1:]
            result.append(fixed)
        else:
            result.append(
                word.capitalize()
            )
    return " ".join(result)


# Tests
tests = [
    "mcdonald's café",
    "it's a wonderful life",
    "hello world",
    "o'brien's pub",
]
for t in tests:
    print(f"  Input: {t}")
    print(f"  .title(): {t.title()}")
    print(f"  Fixed:  {fix_title(t)}")
    print()
