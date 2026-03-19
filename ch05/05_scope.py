# Local variables
def my_function():
    x = 10
    print(f"Inside: {x}")

my_function()
# print(x)  # NameError

# Reading globals is OK
name = "Alice"

def greet():
    print(f"Hello, {name}")

greet()

# Better: pass data through parameters
def increment(count):
    return count + 1

count = 0
count = increment(count)
print(count)  # 1
