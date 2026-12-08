import random
import time

options = ("rock", "paper", "scissors")
running = True

while running:
    player = None

    while player not in options:

        player = str(input("rock, paper, scissors : ")).lower()
        computer = random.choice(options)

    time.sleep(0.1)
    print(f"Player : {player}")
    print(f"Computer : {computer}")

    time.sleep(0.2)
    if player == computer:
        print("tie")
    elif player == "rock" and computer == "scissors":
        print("WIN")
    elif player == "paper" and computer == "rock":
        print("WIN")
    elif player == "scissors" and computer == "paper":
        print("WIN")
    else:
        print("LOSE")
