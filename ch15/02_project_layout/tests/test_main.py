from my_package.main import greet


def test_greet():
    result = greet("Alice")
    assert result == "Hello, Alice!"


def test_greet_empty():
    result = greet("")
    assert result == "Hello, !"
