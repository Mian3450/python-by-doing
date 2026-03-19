import os
import sys
import json
from pathlib import Path

def  calculate_total(items,tax ):
    x = 0
    for item in items:
        x = x + item
    Total = x * (1 + tax)
    unused_var = "hello"
    return Total
