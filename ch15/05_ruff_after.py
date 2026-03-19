from pathlib import Path


def calculate_total(
    items: list[float],
    tax: float,
) -> float:
    total = 0.0
    for item in items:
        total += item
    return total * (1 + tax)
