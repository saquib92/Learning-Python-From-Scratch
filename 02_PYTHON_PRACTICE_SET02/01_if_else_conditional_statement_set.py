# 1. If-Else Conditional Statements


# 1. Write a program that asks the user for a number and prints whether it is positive, negative, or zero.

# no = int(input("Enter a number: "))

# if no == 0:
#     print("The number is zero.")
# elif no > 0:
#     print("The number is positive.")
# else:
#     print("The number is negative.")
    
    
# 2. Create a program that checks if a person is eligible to vote (age >= 18).

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote.")
# elif age == 0:
#     print("Hey, you are just born!")
# else:
#     print("You are not eligible to vote.")
#     print("Please wait until you reach the age of 18 to participate in the democratic process.")
    
    
# 3. Write a program that takes a number from the user and prints “Even” if it is even, otherwise “Odd”.

num = int(input("Enter a number: "))

if(num % 2 == 0):
    print("The number is Even.")
else:
    print("The number is Odd.")