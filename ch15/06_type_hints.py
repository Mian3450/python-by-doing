"""Type hints in practice."""

from dataclasses import dataclass


# Basic types
name: str = "Alice"
age: int = 30
height: float = 5.8
active: bool = True


# Function with type hints
def add(a: int, b: int) -> int:
    return a + b


# Collections
def average(
    numbers: list[float],
) -> float:
    return sum(numbers) / len(numbers)


def word_count(
    text: str,
) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = (
            counts.get(word, 0) + 1
        )
    return counts


# Optional values (str | None)
def find_user(
    user_id: int,
) -> str | None:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)


# Type hints with dataclasses
@dataclass
class Task:
    title: str
    done: bool = False
    priority: int = 1


def high_priority(
    tasks: list[Task],
) -> list[Task]:
    return [
        t for t in tasks
        if t.priority >= 3
    ]


# Demo
if __name__ == "__main__":
    print(add(3, 5))
    print(average([1.0, 2.0, 3.0]))
    print(word_count("the cat sat"))
    print(find_user(1))
    print(find_user(99))

    tasks = [
        Task("Low task", priority=1),
        Task("High task", priority=3),
        Task("Urgent", priority=5),
    ]
    print(high_priority(tasks))
