def celsius_to_fahr(c: float) -> float:
    return c * 9 / 5 + 32

def fahr_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9

temps_c = [0, 20, 37, 100]
for c in temps_c:
    f = celsius_to_fahr(c)
    print(f"{c}°C = {f:.1f}°F")

print()
temps_f = [32, 68, 98.6, 212]
for f in temps_f:
    c = fahr_to_celsius(f)
    print(f"{f}°F = {c:.1f}°C")
