contacts: dict[str, dict] = {}

def add_contact(
    name: str, phone: str,
    email: str, city: str,
    tags: list[str] | None = None,
) -> None:
    contacts[name] = {
        "phone": phone,
        "email": email,
        "city": city,
        "tags": tags or [],
    }

def search_by_city(city: str) -> list[str]:
    results = []
    for name, info in contacts.items():
        if info["city"].lower() == city.lower():
            results.append(name)
    return results

def export_contacts() -> str:
    lines = []
    for name in sorted(contacts):
        info = contacts[name]
        tags = ", ".join(info["tags"])
        lines.append(
            f"{name} | {info['phone']} | "
            f"{info['city']} | [{tags}]"
        )
    return "\n".join(lines)

# Demo
add_contact(
    "Alice", "555-1234",
    "alice@mail.com", "NYC",
    ["work", "python"],
)
add_contact(
    "Bob", "555-5678",
    "bob@mail.com", "NYC",
    ["friend"],
)
add_contact(
    "Charlie", "555-9012",
    "charlie@mail.com", "LA",
)

print("NYC contacts:")
for name in search_by_city("NYC"):
    print(f"  {name}")

print("\nAll contacts:")
print(export_contacts())
