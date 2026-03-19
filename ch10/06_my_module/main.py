# main.py — importing our module
import utils

raw = "  Hello World  "
print(utils.clean(raw))
# hello world

print(utils.word_count(raw))
# 2

print(utils.PI)
# 3.14159

# Or import specific items:
from utils import clean, word_count

print(clean("  PYTHON  "))
# python
