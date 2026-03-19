inventory: dict[str, int] = {}

def add_stock(item: str, qty: int) -> None:
    current = inventory.get(item, 0)
    inventory[item] = current + qty
    print(f"Added {qty} {item}")

def remove_stock(
    item: str, qty: int,
) -> None:
    current = inventory.get(item, 0)
    if current == 0:
        print(f"No {item} in stock.")
        return
    removed = min(qty, current)
    inventory[item] = current - removed
    print(f"Removed {removed} {item}")

def show_inventory() -> None:
    if not inventory:
        print("Empty inventory.")
        return
    for item, qty in sorted(inventory.items()):
        print(f"  {item}: {qty}")

add_stock("apples", 10)
add_stock("bananas", 5)
remove_stock("apples", 3)
show_inventory()
