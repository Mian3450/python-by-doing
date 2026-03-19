list_a = [1, 2, 3, 4, 5]
list_b = [4, 5, 6, 7, 8]

# With a loop
common_loop = []
for item in list_a:
    if item in list_b:
        common_loop.append(item)
print(f"Loop: {common_loop}")

# With sets — cleaner and faster
common_set = list(set(list_a) & set(list_b))
print(f"Sets: {common_set}")
