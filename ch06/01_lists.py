# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]

# Indexing
print(fruits[0])    # apple
print(fruits[-1])   # cherry

# Slicing
nums = [0, 1, 2, 3, 4, 5, 6, 7]
print(nums[2:5])    # [2, 3, 4]
print(nums[:3])     # [0, 1, 2]
print(nums[::2])    # [0, 2, 4, 6]

# Modifying
fruits.append("date")
fruits.insert(0, "avocado")
fruits.remove("banana")
print(fruits)

# Methods
nums = [3, 1, 4, 1, 5, 9]
nums.sort()
print(nums)
print(len(nums))
print(5 in nums)
