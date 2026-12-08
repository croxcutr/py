import random
import time

options = ("rock", "paper", "scissors")
running = True

while running:

    player = None

    while player not in options:
    
        player = str(input("pick one :rock, paper, scissors : ")).lower()
        computer = random.choice(options)
        
    print("rock")
    time.sleep(0.25)
    print("paper")
    time.sleep(0.25)
    print("scissors")
    time.sleep(0.25)
    print("shoot!")
    
    time.sleep(0.12)
    print(f"Player : {player}")
    print(f"Computer : {computer}")

    time.sleep(0.25)
    if player == computer:
        print("It's a Tie!")
    elif player == "rock" and computer == "scissors":
        print("You Won!")
    elif player == "paper" and computer == "rock":
        print("You Won!")
    elif player == "scissors" and computer == "paper":
        print("You Won!")
    else:
        print("You Lose..")
