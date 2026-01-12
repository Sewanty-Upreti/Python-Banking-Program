# Python Banking Program

def show_balance(balance):
    print("\n******** BALANCE ********")
    print(f"Your current balance is Rs.{balance:.2f}")
    print("*************************\n")

def deposit():
    amount=float(input("Enter the amount you want to deposit: "))

    if amount<0:
        print("\n*** Invalid Amount ***\n")
        return 0
    else:
        print("\n*** Deposit Successful ***")
        print(f"Amount Deposited: Rs.{amount:.2f}\n")
        return amount

def withdraw(balance):
    amount=float(input("Enter the amount you want to withdraw: "))

    if amount>balance:
        print("\n*** Insufficient Funds ***\n")
        return 0
    elif amount<0:
        print("\n*** Amount must be greater than 0 ***\n")
        return 0
    else:
        print("\n*** Withdrawal Successful ***")
        print(f"Amount Withdrawn: Rs.{amount:.2f}\n")
        return amount

def main():
    balance = 0
    is_running = True

    while is_running:
        print("\n==============================")
        print("       BANKING PROGRAM        ")
        print("==============================")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice= input("Enter your choice (1-4): ")

        if choice=='1':
            show_balance(balance)
        elif choice=='2':
            balance+= deposit()
        elif choice=='3':
            balance-=withdraw(balance)
        elif choice=='4':
            is_running = False
        else:
            print("\n*** Please enter a valid choice ***\n")

    print("\n==============================")
    print(" Thank You for visiting our bank!")
    print("==============================")

main()


