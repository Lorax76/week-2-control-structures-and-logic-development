# Ask the user to enter the temperature in Fahrenheit
fahrenheit = float(input("Enter temperature in Fahrenheit: "))

# Convert Fahrenheit to Celsius
celsius = (fahrenheit - 32) * 5 / 9

# Print the converted temperature
print("Temperature in Celsius:", round(celsius, 2))

# Check for extreme temperatures first
if celsius > 50 or celsius < -30:
    print("Warning: Temperature is extremely high or low!")

# Check normal temperature conditions
elif celsius > 30:
    print("It's a hot day.")
elif celsius >= 20:
    print("It's a warm day.")
else:
    print("It's a cold day.")

