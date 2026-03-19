# The surprise: input() returns strings
a = input("First number: ")
b = input("Second number: ")
print("With strings:", a + b)

# The fix: convert to int
a = int(a)
b = int(b)
print("With numbers:", a + b)
