#python slot
import random

def spin_row():
    symbols = ['🍉', '🍒', '🍋', '🌟', '👓']
    
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print(" | ".join(row))

def get_payout(row , bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍉':
            return bet * 10
        elif row[0] == '🍒':
            return bet * 3
        elif row[0] == '🍋':
            return bet * 2
        elif row[0] == '🌟':
            return bet * 5
        elif row[0] == '👓':
            return bet * 15
        
    return 0

def main():
    balance = 100
   
    print("******************************")
    print(" Welcome to the Slot Machine! ")
    print(" Symbols : 🍉 🍒 🍋 🌟 👓  ")
    print("******************************")

    while balance > 0:
        print(f"Current Balance: ${balance}")

        bet = input("Enter your bet amount (or 0 to quit): ")

        if not bet.isdigit():
            print("enter valid amount")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient balance. Try again.")
            continue 

        if bet <= 0:
            print("Bet must be greater than zero. Try again.")
            continue

        balance -= bet  

        row = spin_row()
        print("Spinnning ...\n")
        print_row(row)

        payout = get_payout(row , bet )
        if payout > 0:
            print(f"Congratulations! You won ${payout}!")
        else:
            print("No win this time. Try again!")
        balance += payout

        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again != 'y':
            break

print(f"GAME OVER ! ")



if __name__ == "__main__": 
    main()
