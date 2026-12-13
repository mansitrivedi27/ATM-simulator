# SIMPLE ATM SIMULATOR IN PYTHON

balance = 5000
correct_pin = 1234

# Function for User Login
def login():
    pin = int(input("Enter your ATM PIN: "))

    if pin == correct_pin:
        print("\nLogin Successful!")
        return True
    else:
        print("\nIncorrect PIN! Access Denied.")
        return False


# Function to Check Balance
def check_balance():
    print("\nYour Current Balance is Rs.", balance)


# Function to Deposit Money
def deposit():
    global balance

    amount = float(input("\nEnter amount to deposit: "))

    if amount > 0:
        balance += amount
        print("Amount Deposited Successfully!")
        print("Updated Balance: Rs.", balance)
    else:
        print("Invalid Deposit Amount!")


# Function to Withdraw Money
def withdraw():
    global balance

    amount = float(input("\nEnter amount to withdraw: "))

    if amount > 0 and amount <= balance:
        balance -= amount
        print("Please Collect Your Cash.")
        print("Remaining Balance: Rs.", balance)
    elif amount <= 0:
        print("Invalid Withdrawal Amount!")
    else:
        print("Insufficient Balance!")


# Main ATM Program
print("================================")
print("       WELCOME TO ATM")
print("================================")

if login():

    while True:
        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        print("==============================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("\nThank You for Using Our ATM!")
            break

        else:
            print("\nInvalid Choice! Please Try Again.")
