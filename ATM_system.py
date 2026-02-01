# 💳 ATM MACHINE SIMULATION

### 🎯 FEATURES

# * Default balance = 10,000
# * Menu:

#   1. Check Balance
#   2. Deposit
#   3. Withdraw
#   4. Exit
# * Runs until user exits
# * Prevent negative balance

balance = 10000

while True:
    print("\t=== ATM Menu ===")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Your current balance is: ", balance)
    elif choice == 2:
        deposit= int(input("How much money you want to deposit? "))
        balance += deposit
        print("Deposit successful")
    elif choice == 3:
        withdraw = int(input("How much money you want to withdraw? "))
        if withdraw <= balance:
            balance -= withdraw
            print("Withdraw successful")
        else:
            print("Insufficient Amount")
    elif choice == 4:
        print("Thank you for using ATM")
        break
    else:
        print("Please enter valid choice...")
    