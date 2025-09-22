# Rock, Paper, Scissors Game
# This is a simple rock, paper, scissors game where the user plays against the computer.
import random

# Define the choices
youDict = {
    "rock": 0,
    "paper": 1,
    "scissors": -1
}
reverseDict = {
    0: "rock",
    1: "paper",
    -1: "scissors"
}

# Computer makes a choice
computer = random.choice([-1, 0, 1])

# User input
your_str = input("Enter your choice (rock, paper, or scissors): ").lower()

# Validate input
if your_str not in youDict:
    print("Invalid choice!")
else:
    you = youDict[your_str]

    print(f"You chose {reverseDict[you]}")
    print(f"Computer chose {reverseDict[computer]}")

    # Determine the result
    if you == computer:
        print("It's a tie!")
    elif (you == 0 and computer == -1) or \
         (you == 1 and computer == 0) or \
         (you == -1 and computer == 1):
        print("You win!")
    else:
        print("You lose!")
