
balance = 0


def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    
    if amount > 0:
        balance += amount
        print(" Amount Deposited Successfully")
        print("Current Balance: ", balance)
    else:
        print(" Invalid deposit amount")

def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    
    if amount <= 0:
        print(" Invalid withdrawal amount")
    elif amount > balance:
        print(" Insufficient Balance")
    else:
        balance -= amount
        print(" Withdrawal Successful")
        print("Remaining Balance: ", balance)

def check_balance():
    print(" Your Current Balance is: ", balance)


while True:
    print("\n====== BANK MENU ======")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == '1':
        deposit()
    elif choice == '2':
        withdraw()
    elif choice == '3':
        check_balance()
    elif choice == '4':
        print(" Thank you for using our bank system!")
        break
    else:
        print(" Invalid choice. Try again.")
