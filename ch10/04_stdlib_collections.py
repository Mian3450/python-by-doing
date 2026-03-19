# collections: Counter, defaultdict
from collections import (
    Counter, defaultdict,
)

# --- Counter ---
words = (
    "the cat sat on the mat "
    "the cat purred"
).split()
counts = Counter(words)
print("Top 3 words:")
for word, n in counts.most_common(3):
    print(f"  {word}: {n}")

# Count characters
chars = Counter("mississippi")
print(f"\n{dict(chars)}")

# --- defaultdict ---
# Group scores by student
records = [
    ("Alice", 95),
    ("Bob", 87),
    ("Alice", 92),
    ("Bob", 78),
    ("Carol", 90),
]

scores = defaultdict(list)
for name, score in records:
    scores[name].append(score)

print("\nScores by student:")
for name, vals in scores.items():
    avg = sum(vals) / len(vals)
    print(f"  {name}: {vals} ({avg})")
