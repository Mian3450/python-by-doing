age = int(input("Your age: "))

if age < 0:
    print("Age can't be negative.")
elif age >= 18:
    print("You can vote!")
else:
    wait = 18 - age
    print(f"You can vote in {wait} years.")
