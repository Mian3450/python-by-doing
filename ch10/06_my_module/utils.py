# utils.py — a simple module

def clean(text):
    """Strip and lowercase."""
    return text.strip().lower()


def word_count(text):
    """Count words in text."""
    return len(text.split())


PI = 3.14159
