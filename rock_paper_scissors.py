import random

#----------------ROCK PAPER SCISSORS--------------------
options = ("rock", "paper", "scissors")
player = None
computer = random.choice(options)
running = True          #refactor to use this variable later

while running:

    player = None
    computer = random.choice(options)

    while player not in options:
     player = input("Enter your choice (rock, paper, scissors): ").lower()

    print(f"Player : {player}")
    print(f"Computer : {computer}")

    if player == computer:
        print("It's a tie!")
    elif (player == "rock" and computer == "scissors") or \
        (player == "paper" and computer == "rock") or \
        (player == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("ULOSE Computer wins!")

    if not input ("Play again? (y/n): ").lower().startswith('y'):
        running = False
    
print("Thanks for playing!")

'''OUTPUT :-
Enter your choice (rock, paper, scissors): rock
Player : rock
Computer : scissors
You win!
Play again? (y/n): y
Enter your choice (rock, paper, scissors): paper
Player : paper
Computer : rock
You win!
Play again? (y/n): y
Enter your choice (rock, paper, scissors): rock
Player : rock
Computer : paper
ULOSE Computer wins!
Play again? (y/n): n
Thanks for playing!'''

