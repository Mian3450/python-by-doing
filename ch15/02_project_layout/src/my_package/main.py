def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main() -> None:
    """Entry point for the app."""
    print(greet("World"))


if __name__ == "__main__":
    main()
