# Exercise 1: Rectangle Class


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (
            self.width + self.height
        )

    def is_square(self):
        return self.width == self.height

    def __str__(self):
        return (
            f"Rectangle("
            f"{self.width}x"
            f"{self.height})"
        )


# Tests
r = Rectangle(5, 3)
print(r)              # Rectangle(5x3)
print(f"Area: {r.area()}")        # 15
print(f"Perimeter: {r.perimeter()}")
print(f"Square? {r.is_square()}")  # False

s = Rectangle(4, 4)
print(s)
print(f"Square? {s.is_square()}")  # True
