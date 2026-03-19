# The surprise: shared reference
a = [1, 2, 3]
b = a
b.append(4)
print(a)  # [1, 2, 3, 4] — both changed!
print(id(a) == id(b))  # True

# The fix: make a copy
a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)  # [1, 2, 3] — unchanged
print(b)  # [1, 2, 3, 4]
