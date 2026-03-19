# Exercise 5 Solution: TDD Shopping Cart
# Run with: pytest ex5_tdd_cart.py

import pytest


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
        if percent < 0 or percent > 100:
            raise ValueError(
                "Discount must be 0-100"
            )
        self.discount = percent

    def clear(self):
        self.items = []
        self.discount = 0


# --- Tests (written first in TDD) ---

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
    cart.add("Milk", 3.25)
    assert cart.item_count() == 3
    assert cart.total() == 6.75


def test_remove_item():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.add("Bread", 2.00)
    cart.remove("Apple")
    assert cart.item_count() == 1
    assert cart.total() == 2.00


def test_remove_nonexistent():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.remove("Banana")
    assert cart.item_count() == 1


def test_apply_discount():
    cart = ShoppingCart()
    cart.add("Laptop", 100.00)
    cart.apply_discount(10)
    assert cart.total() == 90.00


def test_invalid_discount():
    cart = ShoppingCart()
    with pytest.raises(ValueError):
        cart.apply_discount(150)


def test_clear_cart():
    cart = ShoppingCart()
    cart.add("Apple", 1.50)
    cart.add("Bread", 2.00)
    cart.apply_discount(10)
    cart.clear()
    assert cart.item_count() == 0
    assert cart.total() == 0


def test_discount_after_clear():
    cart = ShoppingCart()
    cart.add("Item", 50.00)
    cart.apply_discount(20)
    cart.clear()
    cart.add("New Item", 100.00)
    # Discount should be reset
    assert cart.total() == 100.00


def test_total_with_many_items():
    cart = ShoppingCart()
    for i in range(10):
        cart.add(f"Item {i}", 10.00)
    assert cart.total() == 100.00
    cart.apply_discount(50)
    assert cart.total() == 50.00
