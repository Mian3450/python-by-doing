a = float(input("Side 1: "))
b = float(input("Side 2: "))
c = float(input("Side 3: "))

if a + b > c and b + c > a and a + c > b:
    print("Valid triangle!")
    if a == b == c:
        print("Type: equilateral")
    elif a == b or b == c or a == c:
        print("Type: isosceles")
    else:
        print("Type: scalene")
else:
    print("Not a valid triangle.")
