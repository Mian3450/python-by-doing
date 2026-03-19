# and — both must be true
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "s3cret":
    print("Welcome, admin.")
else:
    print("Invalid credentials.")

# or — at least one true
age = int(input("Age: "))
if age < 12 or age >= 65:
    print("You get a discount!")
else:
    print("Regular price.")

# not — flips the value
is_banned = False
if not is_banned:
    print("Access granted.")

# The sneaky bug
x = 5
if x == 5 or x == 10:  # correct
    print("match")

if x in (5, 10):  # even better
    print("match")
