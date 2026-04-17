# Set the correct password
correct_password = "python123"

# Set the number of attempts
attempts = 3

# Loop while the user still has attempts
while attempts > 0:
    password = input("Enter password: ")

    # Check if the entered password is correct
    if password == correct_password:
        print("Access granted!")
        break
    else:
        attempts -= 1
        print("Incorrect! ", attempts,"attempts left.")

        # If no attempts are left, allow password reset
        if attempts == 0:
            print("Too many failed attempts.")
            reset = input("Do you want to reset your password? (yes/no): ")

            if reset == "yes":
                correct_password = input("Enter new password: ")
                print("Password reset successful.")
                attempts = 3   # Reset attempts
            else:
                print("Access denied.")


