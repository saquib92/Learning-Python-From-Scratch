# 2. Match Case Statements

# 1. Ask the user to enter a day number (1–7) and print the corresponding day of the week using match case.

# day = int(input("Enter a day number (1-7): "))

# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("Saturday")
#     case 7:
#         print("Sunday")
        
        
# 2. Write a program using 1. match case that simulates a simple calculator. Ask the user for two numbers and an operation (+, -, *, /). 2. Perform the operation using match case

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operator = input("Enter an operator (+, -, *, /): ")

match operator:
    case "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    case "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    case "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    case "/":
        print(f"{num1} / {num2} = {num1 / num2}")
    case _:
        print("Invalid operator. Please use one of the following: +, -, *, /.")
        
        