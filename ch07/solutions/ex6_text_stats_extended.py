# Exercise 6: Extended Text Statistics
import re
from collections import Counter


STOP_WORDS = {
    "the", "a", "an", "is", "are",
    "and", "to", "in", "of", "it",
    "for", "on", "was", "with", "that",
}


def text_stats_extended(text):
    """Extended text statistics."""
    # Basic counts
    words = text.split()
    word_count = len(words)

    # Sentences — smarter splitting
    # Ignore Mr. Mrs. Dr. etc.
    abbrevs = r"(?<!\bMr)(?<!\bMrs)"
    abbrevs += r"(?<!\bDr)(?<!\bSt)"
    pattern = abbrevs + r"[.!?]+"
    sentences = re.findall(
        pattern, text
    )
    sent_count = max(
        len(sentences), 1
    )

    # Reading time (225 words/min avg)
    read_minutes = word_count / 225
    read_seconds = round(
        read_minutes * 60
    )

    # Top 5 words (excluding stop words)
    cleaned = [
        w.lower().strip(".,!?;:'\"")
        for w in words
    ]
    filtered = [
        w for w in cleaned
        if w and w not in STOP_WORDS
    ]
    top_5 = Counter(
        filtered
    ).most_common(5)

    # Readability: avg words/sentence
    avg_wps = word_count / sent_count
    if avg_wps < 15:
        level = "easy"
    elif avg_wps <= 25:
        level = "moderate"
    else:
        level = "hard"

    return {
        "words": word_count,
        "sentences": sent_count,
        "reading_time_sec": read_seconds,
        "top_words": top_5,
        "avg_words_per_sent": round(
            avg_wps, 1
        ),
        "readability": level,
    }


# Test
sample = (
    "Dr. Smith studies Python daily. "
    "Python is a great language for "
    "beginners and experts alike. "
    "Many people use Python to build "
    "web apps. Python makes coding "
    "fun and productive!"
)
stats = text_stats_extended(sample)
for key, val in stats.items():
    print(f"  {key}: {val}")
