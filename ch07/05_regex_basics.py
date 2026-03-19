# Regular expressions: the basics
import re

text = "Call 555-1234 or 555-5678"
phones = re.findall(
    r"\d{3}-\d{4}", text
)
print(phones)
# ['555-1234', '555-5678']

# \d = digit, \w = word char, \s = space
print(re.findall(
    r"\d+", "Room 42, Floor 3"
))  # ['42', '3']

print(re.findall(
    r"\w+", "hello world!"
))  # ['hello', 'world']

print(re.split(
    r"\s+", "one   two  three"
))  # ['one', 'two', 'three']

# . = any character
print(re.findall(
    r"b.t", "bat bot but bet"
))  # ['bat', 'bot', 'but', 'bet']

# --- The big three functions ---
text = "Order #1234 shipped"

# search: first match
match = re.search(r"#(\d+)", text)
if match:
    print(match.group(1))  # 1234

# findall: all matches
nums = re.findall(r"\d+", text)
print(nums)  # ['1234']

# sub: search and replace
clean = re.sub(
    r"#\d+", "#XXXX", text
)
print(clean)
# Order #XXXX shipped
