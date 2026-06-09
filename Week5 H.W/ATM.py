balance = 1000

while True:
    print("\n--- ATM MAIN MENU ---")
    print("1 - Show Balance")
    print("2 - Deposit")
    print("3 - Withdraw")
    print("0 - Exit")
    
    choice = input("Please choose an option: ")

    if choice == "1":
        print(f"\nYour current balance is: {balance} SAR")
    
    elif choice == "2":
        while True:
            print("\nAvailable amounts to deposit: 50, 100, 200, 500 (Press 0 to cancel)")
            try:
                amount = int(input("Enter the amount to deposit: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue

            if amount == 0:
                print("Deposit cancelled. Returning to main menu.")
                break
            elif amount in [50, 100, 200, 500]:
                balance += amount
                print(f"Success! Your new balance is: {balance} SAR")
                break
            else:
                print("Invalid amount! Please select from the allowed amounts.")

    elif choice == "3":
        while True:
            print("\nAvailable amounts to withdraw: 50, 100, 200, 500 (Press 0 to cancel)")
            try:
                amount = int(input("Enter the amount to withdraw: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.")
                continue

            if amount == 0:
                print("Withdrawal cancelled. Returning to main menu.")
                break
            elif amount in [50, 100, 200, 500]:
                if amount <= balance:
                    balance -= amount
                    print(f"Success! Your new balance is: {balance} SAR")
                    break
                else:
                    print("Insufficient funds")
                    break
            else:
                print("Invalid amount! Please select from the allowed amounts.")

    elif choice == "0":
        print("\nThank you for using our ATM. Goodbye!")
        break
    
    else:
        print("\nInvalid choice! Please choose a valid option from the menu.")