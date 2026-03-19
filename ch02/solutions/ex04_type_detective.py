values = [42, 3.14, "42", True, None, 0, "", 0.0]

for v in values:
    print(f"{str(v):<10} -> {type(v).__name__}")
