#Pythin banking program

def show_balance(balance):
    print("**************************")
    print(f"Your current balance is: ${balance:.2f}")
    print("**************************")

def deposit():
    print("**************************")
    amount = float(input("Enter amount to deposit: "))
    print("**************************")

    if amount < 0:
        print("**************************")
        print("Invalid amount")
        print("**************************")
        return 0
    else:
        return amount


def withdraw(withdraw):
    print("**************************")
    amount = float(input("Enter amount to withdraw: "))
    print("**************************")
    return 0

    if amount > withdraw:
        print("**************************")
        print("Insufficient funds")
        print("**************************")
        return 0
    elif amount < 0:
        print("**************************")
        print("Invalid amount , must be greater than 0")
        print("**************************")
        return 0
    else:
        return amount

def main():
    balance = 0
    is_running = True

    while is_running:
        print("**************************")
        print("       Banking Menu       ")
        print("**************************")
        print("Banking Menu:")
        print("1. Show Balance")
        print("2. Deposit") 
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(withdraw)
        elif choice == '4':
            is_running = False
        else:
            print("**************************")
            print("Invalid choice. Please try again.")
            print("**************************")

    print("**************************")
    print("Thank you for using the banking program. Goodbye!")
    print("**************************")
if __name__ == "__main__":
 main()



'''Output :-
**************************
       Banking Menu       
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 1
**************************
Your current balance is: $0.00
**************************
**************************
       Banking Menu       
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 2
**************************
Enter amount to deposit: 100
**************************
**************************
       Banking Menu       
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 1
**************************
Your current balance is: $100.00
**************************
**************************
       Banking Menu
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 3
**************************
Enter amount to withdraw: 50
**************************
**************************
       Banking Menu
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 1
**************************
Your current balance is: $50.00
**************************
**************************
       Banking Menu
**************************
Banking Menu:
1. Show Balance
2. Deposit
3. Withdraw
4. Exit
Choose an option (1-4): 4
**************************
Thank you for using the banking program. Goodbye!
**************************'''