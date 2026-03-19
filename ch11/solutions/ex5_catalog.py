# Exercise 5: Dataclass Catalog
from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    category: str = "general"


class Catalog:
    def __init__(self):
        self.products = []

    def add(self, product):
        self.products.append(product)

    def filter_by_category(self, cat):
        return [
            p for p in self.products
            if p.category == cat
        ]

    def sort_by_price(self, rev=False):
        return sorted(
            self.products,
            key=lambda p: p.price,
            reverse=rev,
        )

    def most_expensive(self):
        if not self.products:
            return None
        return max(
            self.products,
            key=lambda p: p.price,
        )

    def __len__(self):
        return len(self.products)


# Demo
cat = Catalog()
cat.add(Product("Laptop", 999, "tech"))
cat.add(Product("Coffee", 5, "food"))
cat.add(Product("Mouse", 29, "tech"))
cat.add(Product("Tea", 3, "food"))

print(f"Total: {len(cat)} products")

print("\nTech products:")
for p in cat.filter_by_category("tech"):
    print(f"  {p.name}: ${p.price}")

print("\nBy price:")
for p in cat.sort_by_price():
    print(f"  {p.name}: ${p.price}")

top = cat.most_expensive()
print(f"\nMost expensive: {top.name}")
