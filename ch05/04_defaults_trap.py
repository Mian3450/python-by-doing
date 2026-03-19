# The mutable default trap
def add_item_buggy(item, items=[]):
    items.append(item)
    return items

print(add_item_buggy("a"))  # ['a']
print(add_item_buggy("b"))  # ['a', 'b'] — bug!

# The fix: use None
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"))  # ['a']
print(add_item("b"))  # ['b'] — correct!
