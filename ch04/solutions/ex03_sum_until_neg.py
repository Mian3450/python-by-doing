total = 0

while True:
    n = float(input("Number: "))
    if n < 0:
        break
    total += n

print(f"Total: {total}")
