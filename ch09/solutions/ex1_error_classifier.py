# Exercise 1: Error Classifier
# Predict, then verify.

snippets = {
    "a) print(hello)": "NameError",
    "b) int('three')": "ValueError",
    "c) [1,2,3][10]": "IndexError",
    "d) {'a':1}['b']": "KeyError",
    "e) 'hello' + 5": "TypeError",
}

tests = [
    lambda: print(hello),
    lambda: int("three"),
    lambda: [1, 2, 3][10],
    lambda: {"a": 1}["b"],
    lambda: "hello" + 5,
]

for (desc, expected), fn in zip(
    snippets.items(), tests
):
    try:
        fn()
    except Exception as e:
        actual = type(e).__name__
        match = (
            "OK" if actual == expected
            else "WRONG"
        )
        print(
            f"{desc}: {actual} "
            f"[{match}]"
        )
