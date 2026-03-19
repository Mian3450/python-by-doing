def celsius_to_fahrenheit(
    celsius: float,
) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(
    fahrenheit: float,
) -> float:
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def main() -> None:
    """Demo the converter."""
    temps_c = [0, 20, 37, 100]
    for c in temps_c:
        f = celsius_to_fahrenheit(c)
        print(f"{c}C = {f:.1f}F")


if __name__ == "__main__":
    main()
