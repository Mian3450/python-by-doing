def count_words(text: str) -> int:
    return len(text.split())

def count_chars(text: str) -> int:
    return len(text)

def count_non_space(text: str) -> int:
    return len(text.replace(" ", ""))

def analyze_text(text: str) -> None:
    print(f"Words: {count_words(text)}")
    print(f"Chars: {count_chars(text)}")
    nsp = count_non_space(text)
    print(f"Non-space: {nsp}")

text = input("Enter text: ")
analyze_text(text)
