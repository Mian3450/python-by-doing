# Same problem: functions vs OOP

# --- Function approach ---
def create_user(name, email):
    return {
        "name": name,
        "email": email,
        "active": True,
    }


def deactivate_user(user):
    user["active"] = False


def user_str(user):
    status = (
        "active"
        if user["active"]
        else "inactive"
    )
    return (
        f"{user['name']} "
        f"({status})"
    )


# --- Class approach ---
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.active = True

    def deactivate(self):
        self.active = False

    def __str__(self):
        status = (
            "active"
            if self.active
            else "inactive"
        )
        return (
            f"{self.name} ({status})"
        )


# Compare
print("--- Functions ---")
u1 = create_user("Alice", "a@b.com")
deactivate_user(u1)
print(user_str(u1))

print("\n--- Class ---")
u2 = User("Alice", "a@b.com")
u2.deactivate()
print(u2)
