# 4. Recursion in Python

# 1. Write a recursive function factorial(n) that returns the factorial of a number.

'''
    Logic
    4! = 4*3*2*1 = 12*2 = 24
    if n = 4
    n! = n*(n-1)*(n-2)*(n-3)...1 
    till the last number is 1
'''


# def factorial(n):
#     if n == 0:
#         return 1
#     return n*factorial(n-1)


# print(factorial(4))


'''
n = 4
n*(n-1) => 4*(4-1) calling again func factorial(n-1)
'''

# Write a recursive function sum_of_digits(n) that returns the sum of all digits of a given number.

'''
    Logic
    123 = 1 + 2 + 3 => 6
    so if we divide 123/10 what happens actually we want quotient 
    not remainder because remainder we will get 0 when solved fully but 
    on quotient we will get 123 i.e 123*10=1230 if we all all the digits
    we get 1+2+3+0= 6 
    
    also we want to store quotient and and new one to the quotient variable till 0
    
'''


def sum_of_digits(n):
    if n == 0:
        return 0
    # temp = n % 10   # for 123 we get 3 then 2
    # temp1 = n // 10 # for 123 we get 12 then 1
    # return temp + sum_of_digits(temp1)
    return (n % 10) + sum_of_digits(n//10)


print(sum_of_digits(123))
