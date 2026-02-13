
balance = 0
depo=int(input("Enter amount to deposit: "))
def deposit(amount):
    global balance
    balance += amount
    return balance
balance = deposit(depo)
print("Amount deposited. Current balance is:", balance) 
withd=int(input("Enter amount to withdraw: "))
def withdraw(amount):
    global balance
    if amount > balance:
        print("Insufficient balance!")
    else:
        balance -= amount
    return balance
balance = withdraw(withd)
print("Amount withdrawn. Current balance is:", balance)
def check_balance():
    global balance
    return balance
current_balance = check_balance()
print("Your current balance is:", current_balance)




