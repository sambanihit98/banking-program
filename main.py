# ---------------------------------------------------------------------------------
# ---------------------------------------------------------------------------------
# Banking Program

def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")

def deposit():
    print()
    amount = float(input("Enter amount to deposit: "))

    if amount < 0:
        print("Please enter a valid amount!")
        return 0
    else:
        print("Deposit successful!")
        print()
        print("Thank you for depositing!")
        return amount

def withdraw(balance):
    print()
    amount = float(input("Enter amount to withdraw: "))

    if amount > balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("Please enter a valid amount!")
        return 0
    else:
        print("Withdraw successful!")
        print()
        print("Thank you for withdrawing!")
        return amount

def main():

    balance = 0
    running = True

    print()
    print("-------------------------")
    print("---- BANKING PROGRAM ----")
    print("-------------------------")
    print()

    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    while running:
        print()
        print("-----------------------")
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            running = False
        else:
            print("Please enter a valid choice")

    print()
    print("Thank you!")

if __name__ == '__main__':
    main()