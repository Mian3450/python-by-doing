# Inheritance: Shape hierarchy


class Shape:
    def __init__(self, color="black"):
        self.color = color

    def describe(self):
        return f"A {self.color} shape"


class Rectangle(Shape):
    def __init__(
        self, width, height,
        color="black",
    ):
        super().__init__(color)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (
            self.width + self.height
        )

    def describe(self):
        return (
            f"A {self.color} rectangle "
            f"({self.width}x"
            f"{self.height})"
        )


class Square(Rectangle):
    def __init__(
        self, side, color="black"
    ):
        super().__init__(
            side, side, color
        )

    def describe(self):
        return (
            f"A {self.color} square "
            f"({self.width}x{self.width})"
        )


# Demo
r = Rectangle(5, 3, "blue")
print(r.describe())
print(f"Area: {r.area()}")

s = Square(4, "red")
print(s.describe())
print(f"Area: {s.area()}")
