pw = input("Enter a password: ")

has_length = len(pw) >= 8
has_digit = any(c.isdigit() for c in pw)
has_upper = any(c.isupper() for c in pw)

print(f"At least 8 chars: {'PASS' if has_length else 'FAIL'}")
print(f"Contains digit:   {'PASS' if has_digit else 'FAIL'}")
print(f"Contains upper:   {'PASS' if has_upper else 'FAIL'}")

if has_length and has_digit and has_upper:
    print("Password is strong!")
else:
    print("Password is weak.")
