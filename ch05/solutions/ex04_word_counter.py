def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        # Strip punctuation from edges
        clean = word.strip(".,!?;:'\"")
        if clean:
            counts[clean] = counts.get(clean, 0) + 1
    return counts

sample = (
    "The cat sat on the mat. "
    "The cat liked the mat."
)
result = count_words(sample)
for word, n in sorted(result.items()):
    print(f"{word}: {n}")
