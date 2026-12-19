'''
fibonacci series solution using function recursion 
 
    fibonacci series :       0 1 1 2 3 5 8 13 ...
             indices :       0 1 2 3 4 5 6 7 .....

fib(0) = 0
fib(1) = 1
fib(2) = fib(0) + fib(1) 
fib(3) = fib(1) + fib(2) 
fib(4) = fib(2) + fib(3) 
fib(5) = fib(3) + fib(4) 
    .
    .
    .
    .
fib(n) = fib(n-2) + fib(n-1)

'''


def fib(n):
    # base case of recursion to avoid infinite recursion
    if (n == 0 or n == 1) : 
        return n
    return fib(n-2) + fib(n-1)

print(fib(4))   # output is 3


'''
fib(4) = > fib(4-2) + fib(4-1)
fib(4) = > fib(2) + fib(3)
using fib(n-2) + fib(n-1) we get values for both fib(2) + fib(3)
fib(0) + fib(1) + fib(1) + fib(2)
0 + 1 + 1 + fib(0) + fib(1)
0 + 1 + 1 + 0 + 1

3 same as output
'''


