print("=== Number Analyzer ===")
print("Enter numbers. Type 0 to stop.")
print()

numbers = []

while True:
    text = input("Number (0 to stop): ")
    value = float(text)
    if value == 0:
        break
    numbers.append(value)

if not numbers:
    print("No numbers entered.")
else:
    count = len(numbers)
    total = sum(numbers)
    average = total / count
    smallest = min(numbers)
    largest = max(numbers)

    print()
    print(f"Count:   {count}")
    print(f"Sum:     {total}")
    print(f"Average: {average:.2f}")
    print(f"Min:     {smallest}")
    print(f"Max:     {largest}")
