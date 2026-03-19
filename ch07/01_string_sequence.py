# Strings as sequences: indexing, slicing

word = "Python"
print(word[0])    # P
print(word[5])    # n
print(word[-1])   # n (last char)
print(word[-2])   # o

# Slicing
print(word[0:3])   # Pyt
print(word[2:])    # thon
print(word[:4])    # Pyth
print(word[::2])   # Pto (every 2nd)
print(word[::-1])  # nohtyP (reversed)

# Looping over characters
for char in "hello":
    print(char, end=" ")
print()  # h e l l o

# Membership
print("y" in "Python")   # True
print("th" in "Python")  # True

# Strings are IMMUTABLE
name = "Python"
# name[0] = "J"  # TypeError!
# Build a new string instead:
new_name = "J" + name[1:]
print(new_name)  # Jython
