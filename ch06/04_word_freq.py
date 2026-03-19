text = "the cat sat on the mat"
words = text.split()
freq: dict[str, int] = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

for word, count in freq.items():
    print(f"{word}: {count}")
