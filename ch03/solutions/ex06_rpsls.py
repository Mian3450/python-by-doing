import random

options = (
    "rock", "paper", "scissors",
    "lizard", "spock",
)

# Each option beats these two others
wins = {
    "rock": ("scissors", "lizard"),
    "paper": ("rock", "spock"),
    "scissors": ("paper", "lizard"),
    "lizard": ("paper", "spock"),
    "spock": ("rock", "scissors"),
}

player = input("Choose: ").lower().strip()
computer = random.choice(options)
print(f"Computer: {computer}")

if player not in options:
    print("Invalid choice!")
elif player == computer:
    print("Tie!")
elif computer in wins[player]:
    print("You win!")
else:
    print("You lose!")
