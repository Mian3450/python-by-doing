# Exercise 4 demo: using texttools
# Run from solutions/ directory
from ex4_texttools import (
    to_upper, to_snake, word_count,
)
from ex4_texttools.stats import (
    sentence_count,
)

text = "Hello World from Python"

print(to_upper(text))
print(to_snake(text))
print(f"Words: {word_count(text)}")
print(f"Sentences: {sentence_count(text)}")
