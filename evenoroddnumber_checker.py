# Ask the user to enter a number
number = int(input("Enter a positive number: "))

# Check if the number is positive
if number > 0:

    # Check if the number is even and divisible by 5
    if number % 2 == 0 and number % 5 == 0:
        print("The number is even and divisible by 5.")

        # Check if the number is even but not divisible by 5
    elif number % 2 == 0:
        print("The number is even but not divisible by 5.")

        # If the number is not even, it must be odd
    else:
        print(" The number is odd.")

else: 
    # This message shows if the user enters zero or a negative number
    print("Please enter a positive number only.")

        