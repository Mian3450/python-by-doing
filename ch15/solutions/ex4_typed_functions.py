"""Exercise 4: Type-hinted functions."""


def find_longest(
    words: list[str],
) -> str:
    longest = ""
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest


def group_by_length(
    words: list[str],
) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = {}
    for word in words:
        length = len(word)
        if length not in groups:
            groups[length] = []
        groups[length].append(word)
    return groups


# Demo
if __name__ == "__main__":
    sample = [
        "hi", "hello", "hey",
        "greetings", "yo",
    ]
    print(find_longest(sample))
    print(group_by_length(sample))
