print("Enter numbers. Type 0 to stop.")
numbers = []

while True:
    value = float(input("Number: "))
    if value == 0:
        break
    numbers.append(value)

if not numbers:
    print("No numbers entered.")
else:
    count = len(numbers)
    total = sum(numbers)
    average = total / count

    # Median
    s = sorted(numbers)
    mid = count // 2
    if count % 2 == 0:
        median = (s[mid - 1] + s[mid]) / 2
    else:
        median = s[mid]

    # Even vs odd
    evens = 0
    odds = 0
    for n in numbers:
        if int(n) % 2 == 0:
            evens += 1
        else:
            odds += 1

    # Second largest
    largest = max(numbers)
    second = float("-inf")
    for n in numbers:
        if n != largest and n > second:
            second = n

    print(f"\nCount:   {count}")
    print(f"Sum:     {total}")
    print(f"Average: {average:.2f}")
    print(f"Median:  {median}")
    print(f"Min:     {min(numbers)}")
    print(f"Max:     {largest}")
    if second != float("-inf"):
        print(f"2nd max: {second}")
    print(f"Even: {evens}, Odd: {odds}")
