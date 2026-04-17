# Ask the user to enter their score and convert it to an integer
score = int(input("Enter your score: "))

# Check if the score is invalid (less than 0 or greater than 100)
if score < 0 or score > 100:
    print("Invalid score. Score must be between 0 and 100.")

# Check if the score is 90 or above
elif score >= 90:
    print("Grade: A")

# Check if the score is 80 or above
elif score >= 80:
    print("Grade: B")

# Check if the score is 70 or above
elif score >= 70:
    print("Grade: C")

# If none of the above conditions are met, the score is below 70
else:
    print("Grade: F")



