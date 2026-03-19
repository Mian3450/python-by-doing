# Exercise 2 Solution: Palindrome Tests
# Run with: pytest ex2_palindrome.py


def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def test_simple_palindrome():
    assert is_palindrome("racecar") is True


def test_not_palindrome():
    assert is_palindrome("hello") is False


def test_empty_string():
    assert is_palindrome("") is True


def test_single_character():
    assert is_palindrome("a") is True


def test_with_spaces():
    text = "A man a plan a canal Panama"
    assert is_palindrome(text) is True


def test_mixed_case():
    assert is_palindrome("Racecar") is True


def test_two_characters_same():
    assert is_palindrome("aa") is True


def test_two_characters_different():
    assert is_palindrome("ab") is False


def test_numeric_string():
    assert is_palindrome("12321") is True


def test_numeric_not_palindrome():
    assert is_palindrome("12345") is False


def test_single_word_palindrome():
    assert is_palindrome("level") is True


def test_spaces_only():
    assert is_palindrome("   ") is True
