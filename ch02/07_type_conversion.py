# String to number
age = int("25")
price = float("9.99")

# Number to string
text = str(42)

# Truthiness
print(bool(1))        # True
print(bool(0))        # False
print(bool("hello"))  # True
print(bool(""))       # False
print(bool(None))     # False

# Common mistake: int("3.14") crashes!
# Fix: float first, then int
number = int(float("3.14"))
print(number)  # 3

# Check type with type()
value = input("Enter something: ")
print(type(value))  # <class 'str'>
