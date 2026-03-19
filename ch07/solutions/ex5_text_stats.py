# Exercise 5: Text Statistics


def text_stats(text):
    """Return text statistics as a dict."""
    # Characters (no spaces)
    chars = len(text.replace(" ", ""))

    # Words
    words = text.split()
    word_count = len(words)

    # Sentences (split on . ! ?)
    sentences = 0
    for char in text:
        if char in ".!?":
            sentences += 1
    # At least 1 if there's text
    sentences = max(sentences, 1)

    # Average word length
    if word_count > 0:
        total_len = sum(
            len(w.strip(".,!?;:"))
            for w in words
        )
        avg_len = total_len / word_count
    else:
        avg_len = 0

    return {
        "characters": chars,
        "words": word_count,
        "sentences": sentences,
        "avg_word_length": round(
            avg_len, 1
        ),
    }


# Test
sample = (
    "Python is a great language. "
    "It is easy to learn. "
    "Many people use it daily!"
)
stats = text_stats(sample)
for key, value in stats.items():
    print(f"  {key}: {value}")
