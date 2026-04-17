# Import the time module to allow delays (lockout timer)
import time

# Set the correct password
correct_password = "python123"

# Set the number of allowed attempts
attempts = 3

# Main loop to allow retry after lockout or password reset
while True:

    # Loop to allow the user limited login attempts
    while attempts > 0:
        # Ask the user to enter a password
        password = input("Enter password: ")

        # Check if the entered password is correct
        if password == correct_password:
            print("Access granted!")
            exit() 
# Exit the program if login is successful
        else:
            attempts -= 1  # Reduce the number of attempts
            print(f"Incorrect! {attempts} attempts left.")

    # This code runs when the user has no attempts left
    print("Too many failed attempts.")
    print("Account locked for 10 seconds...")

    # Lock the user out for 10 seconds
    time.sleep(10)

    # Ask the user if they want to reset their password
    choice = input("Do you want to reset your password? (yes/no): ").lower()

    # If the user chooses to reset the password
    if choice == "yes":
        correct_password = input("Enter a new password: ")
        print("Password reset successful. Please log in again.")
    else:
        # Exit the program if the user does not want to reset the password
        print("Access denied.")
        exit()

    # Reset attempts so the user can try again
    attempts = 3
