# One creative approach without if/else:
# use two separate converters and let
# the user pick by running the right one.

print("=== Temperature Converter ===")
print("1 - Celsius to Fahrenheit")
print("2 - Fahrenheit to Celsius")
print()

choice = input("Enter 1 or 2: ")

# A creative trick: compute both,
# print based on choice string
c = input("Enter temperature: ")
temp = float(c)
to_f = temp * 9 / 5 + 32
to_c = (temp - 32) * 5 / 9

# This works but is clunky —
# if/else (Chapter 3) makes it clean!
result = (
    f"{temp}°C = {to_f}°F"
    * (choice == "1")
    + f"{temp}°F = {to_c:.1f}°C"
    * (choice == "2")
)
print(result)
