# Before ruff:
# - Unused imports: os, sys, json
# - Whitespace issues in function def
# - Unused variable: unused
# - == True instead of just flag
# - PascalCase variable names
#
# After ruff check + ruff format:

from collections import Counter


def process_data(
    data: list[float],
    flag: bool,
) -> list[float]:
    result = []
    for item in data:
        if flag:
            result.append(item * 2)
    return result


# Demo
if __name__ == "__main__":
    nums = [1.0, 2.0, 3.0, 4.0]
    print(process_data(nums, True))
    print(process_data(nums, False))
