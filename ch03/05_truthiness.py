# Pythonic: use truthiness for empty checks
name = input("Name: ")
if name:
    print(f"Hello, {name}")
else:
    print("You didn't enter a name.")

# Zero is falsy, nonzero is truthy
items_in_cart = 3
if items_in_cart:
    print("Ready to checkout")
