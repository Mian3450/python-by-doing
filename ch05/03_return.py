# Return vs print
def add_print(a, b):
    print(a + b)

def add_return(a, b):
    return a + b

# Caller can use the returned value
total = add_return(3, 5) * 2
print(total)  # 16

# Returning multiple values
def divide(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide(17, 5)
print(f"17 / 5 = {q} remainder {r}")
