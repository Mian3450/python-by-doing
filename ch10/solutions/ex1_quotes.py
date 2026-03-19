# Exercise 1: Random Quote — quotes.py
import random

QUOTES = [
    "Code is read more than written.",
    "Simple is better than complex.",
    "Errors should never pass silently.",
    "Readability counts.",
    "Now is better than never.",
    "Explicit is better than implicit.",
    "Flat is better than nested.",
    "Practicality beats purity.",
    "In the face of ambiguity, refuse "
    "the temptation to guess.",
    "There should be one obvious way "
    "to do it.",
]


def get_random():
    """Return a random quote."""
    return random.choice(QUOTES)


if __name__ == "__main__":
    print("Random quote:")
    print(f"  {get_random()}")
    print(f"  {get_random()}")
