# Essential string methods

# --- Case methods ---
text = "Hello, World!"
print(text.lower())       # hello, world!
print(text.upper())       # HELLO, WORLD!
print(text.title())       # Hello, World!
print(text.capitalize())  # Hello, world!

# Normalize user input
answer = "  YES  "
clean = answer.strip().lower()
print(clean == "yes")     # True

# --- Searching ---
text = "banana"
print(text.find("an"))    # 1
print(text.find("xyz"))   # -1
print(text.count("a"))    # 3

# .find() gotcha: -1 is a valid index!
word = "hello"
pos = word.find("xyz")    # -1
if pos != -1:
    print(f"Found at {pos}")
else:
    print("Not found")

# --- Checking content ---
print("123".isdigit())    # True
print("abc".isalpha())    # True
print("Hello".startswith("He"))  # True
print("Hello".endswith("lo"))    # True

# --- Stripping ---
raw = "  hello   \n"
print(repr(raw.strip()))   # 'hello'
print(repr(raw.lstrip()))  # 'hello   \n'
print(repr(raw.rstrip()))  # '  hello'

price = "$19.99"
print(price.strip("$"))    # 19.99

# --- Split and Join ---
sentence = "one two three"
words = sentence.split()
print(words)  # ['one', 'two', 'three']

csv_line = "Alice,30,NYC"
parts = csv_line.split(",")
print(parts)  # ['Alice', '30', 'NYC']

joined = " - ".join(words)
print(joined)  # one - two - three

# split() vs split(" ")
text = "a  b   c"
print(text.split())
# ['a', 'b', 'c']
print(text.split(" "))
# ['a', '', 'b', '', '', 'c']

# --- Replace ---
text = "I like cats. Cats are great."
new = text.replace("cats", "dogs")
print(new)
# I like dogs. Cats are great.

# --- Chaining ---
raw = "  HELLO, World!  "
clean = raw.strip().lower()
print(clean)  # "hello, world!"
