# Iterating a string
for char in "Python":
    print(char)

# Iterating a list
colors = ["red", "green", "blue"]
for color in colors:
    print(f"I like {color}")

# Counting vowels
text = input("Enter text: ")
vowels = "aeiouAEIOU"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(f"Vowels: {count}")
