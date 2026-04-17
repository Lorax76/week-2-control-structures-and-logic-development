# Ask the user to enter their score
score = int(input("Enter your score: "))

# Check for invalid scores first (edge cases)
if score < 0 or score > 100:
    print("Invalid score. Please enter a value between 0 and 100.")

    # Grade A
elif score >= 90:
    print("Grade: A")
    print("Feedback: Excellent work! You did really well.")

# Grade B
elif score >= 80:
    print("Grade: B")
    print("Feedback: Great job! Keep it up.")

    # Grade C
elif score >= 70:
    print("Grade: C")
    print("Feedback: Good effort, but there's room for improvement .")

    # Anything below 70 is a fail
else:
    print("Grade: F")
    print("Feedback: You need more practice. Don't give up.")