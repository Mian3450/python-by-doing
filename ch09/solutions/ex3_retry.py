# Exercise 3: Retry Logic
import random


def retry(func, max_attempts=3):
    """Retry func up to max_attempts.
    Returns result on success.
    Raises last exception on failure."""
    last_error = None
    for attempt in range(
        1, max_attempts + 1
    ):
        try:
            return func()
        except Exception as e:
            last_error = e
            print(
                f"  Attempt {attempt} "
                f"failed: {e}"
            )
    raise last_error


# Test: function that randomly fails
def flaky_operation():
    """Succeeds ~50% of the time."""
    if random.random() < 0.5:
        raise ConnectionError(
            "Server unreachable"
        )
    return "Success!"


# Run several times
random.seed(42)
for i in range(3):
    print(f"\nTrial {i + 1}:")
    try:
        result = retry(
            flaky_operation,
            max_attempts=3,
        )
        print(f"  Result: {result}")
    except ConnectionError as e:
        print(f"  Gave up: {e}")
