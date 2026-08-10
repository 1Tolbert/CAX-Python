# Creating a script for a simple calculatorthat tahes user's inputs 

number1 = float(input("Enter the first number: "))
number2 = float(input("Enter the second number: "))

operation = input("What operation do you want to perform? Enter the operation (+, -, *, /): ")
    
# Using the "If" statement to perform the operation based on the user's input
if operation == "+":
    calculate = round(number1 + number2, 3)
elif operation == "-":
    calculate = round(number1 - number2, 3)
elif operation == "*":
    calculate = round(number1 * number2, 3)
elif operation == "/":
    calculate = round(number1 / number2, 3)

print(f"The result of {number1} {operation} {number2} is: {calculate}")

