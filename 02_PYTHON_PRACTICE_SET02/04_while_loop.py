# 4. While Loops

# 1. Print numbers from 1 to 10 using a while loop.

# i = 0
# while i < 11:
#     print(i)
#     i +=1
    
    
# 2. Write a program that keeps asking the user to enter a password until they enter the correct one.

# password = "python123"
# user_pass = input("Enter the password: ")

# while user_pass != password:
#     print("Incorrect password. Please try again.")
#     user_pass = input("Enter the password: ")

# print("Password correct. Access granted.")


# 3. Use a while loop to reverse a given number (e.g., 123 → 321)

no = int(input("Enter a number: "))
reverse = 0

while no > 0:
    digit = no % 10
    reverse = reverse * 10 + digit
    no = no // 10
print("Reversed number:", reverse)