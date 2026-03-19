# @dataclass: auto-generated boilerplate
from dataclasses import dataclass


@dataclass
class Point:
    x: float
    y: float


@dataclass
class Product:
    name: str
    price: float
    category: str = "general"

    def total_value(self):
        return self.price

    def display(self):
        return (
            f"{self.name} "
            f"(${self.price:.2f})"
        )


# Point demo
p1 = Point(3.0, 4.0)
p2 = Point(3.0, 4.0)
print(p1)          # Point(x=3.0, y=4.0)
print(p1 == p2)    # True

# Product demo
item = Product("Coffee", 4.99)
print(item)
print(item.display())

# Sorting works with order=True
@dataclass(order=True)
class Score:
    value: int
    name: str

scores = [
    Score(85, "Alice"),
    Score(92, "Bob"),
    Score(78, "Carol"),
]
scores.sort()
for s in scores:
    print(f"  {s.name}: {s.value}")
