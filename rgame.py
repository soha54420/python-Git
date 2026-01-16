import random

'''#print(help(random))

low = 1
high = 100
options =("rock","paper","scissors")
cards = [ "2" , "3" , "4" , "5" , "6" , "7" , "8" , "9" , "10" , "J" , "Q" , "K" , "A" ]

#num = random.randint(low,high) #inclusive of both
#num = random.random() #for float between 0 and 1
#option = random.choice(options) #chosse random element from a list/tuple
#random.shuffle(cards) #shuffles the list in place

print(cards)'''

#----------------NUMBER GUESSING GAME--------------------   

low = 1
high = 100
answer = random.randint(low,high)
guesses = 0
is_running = True

print("Welcome to the number guessing game!")
print(f"Select a number between {low} and {high}.")

while is_running:
    guess = input("Enter your guess: ")
   
    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < low or guess > high:
            print(f"Please enter a number between {low} and {high}.")
        elif guess < answer:
            print("Too low! Try again.")
        elif guess > answer:
            print("Too high! Try again.")
        else:
            print(f"CORRECT! You guessed the number {answer} in {guesses} attempts.")
            print(f"number of guesses: {guesses}")
            is_running = False
    else:
        print("Invalid guess. ")
        print(f"Please enter a valid number between {low} and {high}.")
       
   

'''OUTPUT :-
Welcome to the number guessing game!
Select a number between 1 and 100.
Enter your guess: 50
Too low! Try again.
Enter your guess: 78
Too high! Try again.
Enter your guess: 65
Too low! Try again.
Enter your guess: 69
Too low! Try again.
Enter your guess: 74
Too high! Try again.
Enter your guess: 70
CORRECT! You guessed the number 70 in 6 attempts.
number of guesses: 6'''

