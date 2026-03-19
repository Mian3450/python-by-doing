person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
}

# Access
print(person["name"])
email = person.get("email", "N/A")
print(email)

# Modify
person["email"] = "alice@example.com"
person["age"] = 31
del person["email"]

# Loop
scores = {
    "Alice": 92,
    "Bob": 85,
    "Charlie": 78,
}
for name, score in scores.items():
    print(f"{name}: {score}")
