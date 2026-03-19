# Raising exceptions


def set_age(age):
    """Validate and set age."""
    if not isinstance(age, int):
        raise TypeError(
            "Age must be an integer"
        )
    if age < 0 or age > 150:
        raise ValueError(
            f"Age must be 0-150, "
            f"got {age}"
        )
    return age


# Valid
print(set_age(30))  # 30

# Invalid — catch each
try:
    set_age("twenty")
except TypeError as e:
    print(f"Type error: {e}")

try:
    set_age(-5)
except ValueError as e:
    print(f"Value error: {e}")

try:
    set_age(200)
except ValueError as e:
    print(f"Value error: {e}")


# --- Validation function ---
def validate_positive(name, value):
    """Ensure value is positive."""
    if value <= 0:
        raise ValueError(
            f"{name} must be > 0, "
            f"got {value}"
        )


try:
    validate_positive("price", -5)
except ValueError as e:
    print(e)
