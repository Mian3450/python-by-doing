age = int(input("Age: "))

if age < 0:
    print("Invalid age.")
elif age < 12:
    price = 5
elif age < 18:
    price = 8
elif age < 65:
    price = 12
else:
    price = 8

if age >= 0:
    print(f"Ticket price: ${price}")
