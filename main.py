import random
import time

BLUE = "\033[94m"
RESET = "\033[0m"

player = None
options = ("Rock", "Paper", "Scissors")

print(f"{BLUE}Game{RESET}")
player = input("Pick a Choice : Rock, Paper, Scissors? : ").capitalize()
computer = random.choice(options)

print(f"Player : {player}")
time.sleep(0.35)
print(f"Computer : {computer}")

if player == computer:
    print("It's a Tie!")
elif player == "Rock" and computer == "Scissors":
    print("You Won!")
elif player == "Paper" and computer == "Rock":
    print("You Won!")
elif player == "Scissors" and computer == "Paper":
    print("You Won1")
else:
    print("You Lose.")
