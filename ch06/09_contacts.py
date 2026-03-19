contacts: dict[str, dict[str, str]] = {}

def add_contact(
    name: str, phone: str, email: str,
) -> None:
    contacts[name] = {
        "phone": phone,
        "email": email,
    }
    print(f"Added {name}.")

def find_contact(name: str) -> None:
    info = contacts.get(name)
    if info:
        print(f"Name:  {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
    else:
        print(f"{name} not found.")

def list_contacts() -> None:
    if not contacts:
        print("No contacts.")
        return
    for name in sorted(contacts):
        phone = contacts[name]["phone"]
        print(f"  {name}: {phone}")

while True:
    print("\n=== Contact Book ===")
    print("1. Add  2. Find  3. List  4. Quit")
    choice = input("Choose: ").strip()

    match choice:
        case "1":
            n = input("Name: ")
            p = input("Phone: ")
            e = input("Email: ")
            add_contact(n, p, e)
        case "2":
            n = input("Name: ")
            find_contact(n)
        case "3":
            list_contacts()
        case "4":
            print("Goodbye!")
            break
        case _:
            print("Invalid choice.")
