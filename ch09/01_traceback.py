# Multi-level traceback demo


def get_initial(name):
    return name[0].upper()


def format_user(user):
    first = get_initial(
        user["first"]
    )
    return f"{first}. {user['last']}"


def print_users(users):
    for u in users:
        print(format_user(u))


# Second user has empty first name
users = [
    {"first": "Alice", "last": "A"},
    {"first": "", "last": "B"},
]

# This will produce a traceback:
# IndexError: string index out of range
# Fix: check for empty string
print_users(users)
