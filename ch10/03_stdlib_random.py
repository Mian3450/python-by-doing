# random module
import random

# Random integer (inclusive)
print(random.randint(1, 100))

# Random float [0, 1)
print(random.random())

# Random choice from a list
colors = ["red", "blue", "green"]
print(random.choice(colors))

# Shuffle a list in place
cards = list(range(1, 11))
random.shuffle(cards)
print(f"Shuffled: {cards}")

# Sample without replacement
lottery = random.sample(
    range(1, 50), 6
)
print(f"Lottery: {sorted(lottery)}")

# Reproducible with seed
random.seed(42)
print(random.randint(1, 100))  # 82
random.seed(42)
print(random.randint(1, 100))  # 82
