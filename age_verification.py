# Ask the user to enter their age and convert the input to an integer
age = int(input("Enter your age: "))

# Check if the age entered is a negative number
if age < 0:
    print("Error: Age cannot be a negative number.")

    # Check if the user is a senior citizen (65 years or older)
elif age >= 65:
    print("You are a senior citizen and eligible to vote.")

    # Check if the user is eligible to vote (18 years or older)
elif age >= 18:
    print("You are eligible to vote.")

    # If none of the above conditions are met, the user is under 18
else:
    print("You are not eligible to vote.")