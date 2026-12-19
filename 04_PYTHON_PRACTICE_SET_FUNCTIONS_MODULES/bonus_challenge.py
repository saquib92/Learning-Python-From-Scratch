# 7. Bonus Challenges

# 1.Write a recursive fibonacci(n) that prints the first n Fibonacci function numbers.

# def fibonacci(n):
#     """Return the nth Fibonacci number.

#     The sequence starts with 1, 1, and each next value is the sum of the
#     previous two values.
#     """
#     if n == 0 or n == 1:
#         return 1
#     return fibonacci(n - 1) + fibonacci(n - 2)


# print(fibonacci(4))


# def fibonacci_list(n):
#     fib = [0, 1]
#     for i in range(2, n):
#         fib.append(fib[-1]+fib[-2])
#     return fib[: n]

# print(fibonacci_list(4))


#  When the loop starts for the first iteration:

# i = 2
# the list is still:
# fib = [0, 1]
# So:

# fib[-1] means the last value → 1
# fib[-2] means the second last value → 0
# fib.append(fib[-1] + fib[-2])
# fib.append(1 + 0)
# fib.append(1)
# So the first iteration adds the third Fibonacci number.

# That is why it works:

# the loop starts from 2 because the first two values are already present
# each iteration uses the last two values to create the next one
# So for the first iteration:

# n is not the value being used in the math
# i is just the loop counter
# the actual calculation uses the list values fib[-1] and fib[-2]
# [0, 1, 1]
# i = 3
# fib[-1] = 1
# fib[-2] = 1
# fib.append(fib[-1] + fib[-2])
# fib.append(1 + 1)
# [0, 1, 1, 2]
# for i = 2, it adds the 3rd value
# for i = 3, it adds the 4th value
# That is why the loop runs for 2 and 3 when n = 4.


# 2. Write a function safe_divide(a, b) that returns the result of a / b, but returns "Cannot divide by zero" if b is 0


# def safe_divide(a, b):
#     if b == 0:
#         return "Cannot divide by zero"
#     return a/b

# print(safe_divide(2, 3))


# 3.  Create a small module my_utils.py with a function is_even(n) that returns True if n is even. Import and use it in another Python file

import my_utils

print(my_utils.is_even(5))