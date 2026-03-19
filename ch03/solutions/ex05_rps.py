import random

options = ("rock", "paper", "scissors")
player = input("rock/paper/scissors: ").lower()
computer = random.choice(options)

print(f"Computer chose: {computer}")

if player not in options:
    print("Invalid choice!")
elif player == computer:
    print("It's a tie!")
elif (
    (player == "rock" and computer == "scissors")
    or (player == "paper" and computer == "rock")
    or (player == "scissors" and computer == "paper")
):
    print("You win!")
else:
    print("You lose!")
