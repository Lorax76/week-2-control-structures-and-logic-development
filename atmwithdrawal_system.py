# Starting balance in the account
balance = 500

# Set the correct PIN for the ATM
correct_pin = 5462

# Ask the user to enter their PIN
entered_pin = int(input("Enter your PIN: "))

# Check if the PIN is correct
if entered_pin != correct_pin:
    print("Incorrect PIN. Access denied.")

else:
    # Ask the user how much money they want to withdraw
    withdraw_amount = int(input("Enter withdrawal amount: "))

    # Check if the withdrawal amount is a multiple of 10
    if withdraw_amount % 10 != 0:
       print("Withdrawal amount must be in multiples of 10.")

       # Check if the user has enough balance
    elif withdraw_amount > balance:
        print("Insufficient funds!")

    else:
        # Deduct the withdrawal amount from the balance
        balance -=  withdraw_amount
        print(f"Withdrawal successful! Remaining balance: {balance}")
