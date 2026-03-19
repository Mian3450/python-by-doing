# texttools/stats.py


def word_count(text):
    """Count words."""
    return len(text.split())


def char_count(text):
    """Count non-space characters."""
    return len(text.replace(" ", ""))


def sentence_count(text):
    """Count sentences (by . ! ?)."""
    count = 0
    for ch in text:
        if ch in ".!?":
            count += 1
    return max(count, 1)
