# Exercise 3: Counter Analysis
import re
from collections import Counter
from pathlib import Path


def top_words(path, n=5):
    """Find n most common words."""
    text = Path(path).read_text(
        encoding="utf-8"
    )
    # Extract words, lowercase
    words = re.findall(
        r"[a-zA-Z]+", text.lower()
    )
    counts = Counter(words)
    print(f"Top {n} words in {path}:")
    for word, count in (
        counts.most_common(n)
    ):
        print(f"  {word:<15} {count}")
    print(f"\nTotal unique: {len(counts)}")


# Create a sample file to test
sample = Path("sample_text.txt")
sample.write_text(
    "The cat sat on the mat. "
    "The cat liked the mat. "
    "A dog sat on a rug. "
    "The dog and the cat played.",
    encoding="utf-8",
)

top_words("sample_text.txt", 5)
