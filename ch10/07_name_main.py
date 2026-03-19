# __name__ == "__main__" pattern


def hello(name):
    """Return a greeting."""
    return f"Hello, {name}!"


def farewell(name):
    """Return a farewell."""
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    # Only runs when executed directly
    # NOT when imported
    print(hello("World"))
    print(farewell("World"))
    print()
    print("This is a demo.")
    print("Import this module to use")
    print("hello() and farewell().")
