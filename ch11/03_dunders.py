# Dunder methods: __str__, __repr__, __eq__


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return (
            f"{self.name}: "
            f"${self.price:.2f}"
        )

    def __repr__(self):
        return (
            f"Product('{self.name}', "
            f"{self.price})"
        )

    def __eq__(self, other):
        return (
            self.name == other.name
            and self.price == other.price
        )

    def __lt__(self, other):
        return self.price < other.price


# Demo
a = Product("Coffee", 4.99)
b = Product("Coffee", 4.99)
c = Product("Tea", 3.50)

print(a)           # Coffee: $4.99
print(repr(a))     # Product('Coffee', 4.99)
print(a == b)      # True
print(a == c)      # False

# Sorting works because of __lt__
items = [a, c, Product("Juice", 5.99)]
items.sort()
for item in items:
    print(f"  {item}")
