# 6. Variable Scope and Doc strings

# 1. Write a function increment() that has a local variable 0 and increments it by      counter initialized to 1 each time it is called. Observe whether the value persists across function calls.

def increment():
    counter = 0
    counter += 1
    return counter


print(increment())

# 2. Write a function multiply(a, b) that has a proper docstring explaining what it does. Then use help(multiply) to display the docstring.


def multiply(a, b):
    '''
        The function multiply takes two variables as arguments a and b
        and multiplies them and gives desired output
    '''

    return a * b


print(multiply.__doc__)
print(multiply(1, 2))
