# *args — variable positional arguments
def sum_all(*args):
    total = 0
    for n in args:
        total += n
    return total

print(sum_all(1, 2, 3))
print(sum_all(10, 20, 30, 40))

# **kwargs — variable keyword arguments
def build_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

build_profile(
    name="Alice",
    age=30,
    city="NYC",
)
