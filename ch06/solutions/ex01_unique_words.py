sentence = input("Enter a sentence: ")
words = sentence.lower().split()
unique = sorted(set(words))
print(f"Unique words: {unique}")
