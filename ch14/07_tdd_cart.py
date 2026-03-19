# 07_tdd_cart.py
# TDD step-by-step: Shopping Cart
# Run with: pytest 07_tdd_cart.py


class ShoppingCart:
    def __init__(self):
        self.items = []
        self.discount = 0

    def add(self, name, price):
        self.items.append(
            {"name": name, "price": price}
        )

    def remove(self, name):
        self.items = [
            i for i in self.items
            if i["name"] != name
        ]

    def item_count(self):
        return len(self.items)

    def total(self):
        subtotal = sum(
            i["price"] for i in self.items
        )
        reduction = (
            subtotal * self.discount / 100
        )
        return subtotal - reduction

    def apply_discount(self, percent):
        self.discount = percent


# --- Tests (written FIRST in TDD) ---

def test_new_cart_is_empty():
    cart = ShoppingCart()
    assert cart.total() == 0
    assert cart.item_count() == 0


def test_add_one_item():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    assert cart.item_count() == 1
    assert cart.total() == 1.50


def test_add_multiple_items():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.add("Bread", 2.00)
    assert cart.item_count() == 2
    assert cart.total() == 3.50


def test_remove_item():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.add("Bread", 2.00)
    cart.remove("Apple")
    assert cart.item_count() == 1
    assert cart.total() == 2.00


def test_remove_nonexistent_item():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.remove("Banana")
    assert cart.item_count() == 1


def test_apply_discount():
    cart = ShoppingCart()
    cart.add("Laptop", 100.00)
    cart.apply_discount(10)
    assert cart.total() == 90.00


def test_discount_on_multiple_items():
    cart = ShoppingCart()
    cart.add("Item A", 50.00)
    cart.add("Item B", 50.00)
    cart.apply_discount(20)
    assert cart.total() == 80.00


def test_zero_discount():
    cart = ShoppingCart()
    cart.add("Item", 25.00)
    cart.apply_discount(0)
    assert cart.total() == 25.00
