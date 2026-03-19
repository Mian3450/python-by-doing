def check_password(pw: str) -> str:
    has_length = len(pw) >= 8
    has_digit = any(c.isdigit() for c in pw)
    has_upper = any(c.isupper() for c in pw)
    has_special = any(
        not c.isalnum() for c in pw
    )

    score = sum([
        has_length, has_digit,
        has_upper, has_special,
    ])

    if score <= 1:
        return "weak"
    elif score <= 3:
        return "medium"
    else:
        return "strong"

tests = ["abc", "abcdefgh", "Abcdefg1!"]
for pw in tests:
    strength = check_password(pw)
    print(f"'{pw}' -> {strength}")
