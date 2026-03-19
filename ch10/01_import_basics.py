# Import styles compared
import math

# Style 1: import module
print(math.sqrt(16))   # 4.0
print(math.pi)         # 3.14159...

# Style 2: import specific items
from math import sqrt, ceil
print(sqrt(25))        # 5.0
print(ceil(4.3))       # 5

# Style 3: alias
import datetime as dt
today = dt.date.today()
print(f"Today: {today}")

# DON'T: from math import *
# Pollutes namespace, hides origins
