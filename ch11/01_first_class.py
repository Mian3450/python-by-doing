# Your first class


class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        return f"{self.name} says Woof!"

    def describe(self):
        return (
            f"{self.name} is a "
            f"{self.breed}"
        )


# Create instances
rex = Dog("Rex", "Labrador")
luna = Dog("Luna", "Poodle")

print(rex.bark())
# Rex says Woof!
print(luna.describe())
# Luna is a Poodle

# Each has its own data
print(rex.name)   # Rex
print(luna.name)  # Luna
