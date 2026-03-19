# Positional arguments
def describe(name, age):
    print(f"{name} is {age}")

describe("Alice", 30)

# Keyword arguments — order doesn't matter
describe(age=30, name="Alice")

# Mixed — positional first
describe("Alice", age=30)
