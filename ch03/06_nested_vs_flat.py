# Nested — harder to read
age = int(input("Age: "))
has_id = input("Have ID? (y/n): ")

if age >= 18:
    if has_id == "y":
        print("Entry allowed.")
    else:
        print("Need ID.")
else:
    print("Too young.")

# Flattened — easier to read
if age < 18:
    print("Too young.")
elif has_id != "y":
    print("Need ID.")
else:
    print("Entry allowed.")
