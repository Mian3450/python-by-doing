# Encoding and Unicode basics

# Python 3 strings are Unicode
greeting = "Привет мир"
emoji = "Python is fun! 🐍"
print(greeting)
print(emoji)
print(f"Emoji string length: {len(emoji)}")

# encode: text -> bytes
text = "café"
raw = text.encode("utf-8")
print(raw)        # b'caf\xc3\xa9'
print(type(raw))  # <class 'bytes'>

# decode: bytes -> text
back = raw.decode("utf-8")
print(back)       # café

# UTF-8 is the default
print("café".encode())  # same as utf-8
