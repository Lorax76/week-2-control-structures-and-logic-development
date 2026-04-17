# This program checks if a number is even or odd
# and also checks if the number is divisible by 5

# Ask the user if they want to start the program
choice = "yes"

# Keep running the program while the user says yes
while choice == "yes":

# Ask the user to enter a number
 num = int(input("Enter a number: "))

 # Check if the number is even or odd
 if num % 2 == 0:
  print("The number is even.")
 else:
  print("The number is odd.")

  # Check if the number is divisible by 5
  if num % 5 == 0:
   print("The number is divisible by 5.")
  else:
   print("The number is not divisible by 5.")

   