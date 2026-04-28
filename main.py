import operations

while True:
    print("\n--- ATM MENU ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Statement")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        operations.check_balance()

    elif choice == 2:
        amount = int(input("Enter amount: "))
        operations.deposit(amount)

    elif choice == 3:
        amount = int(input("Enter amount: "))
        operations.withdraw(amount)

    elif choice == 4:
        operations.show_statement()

    elif choice == 5:
        break

    else:
        print("Invalid Choice")