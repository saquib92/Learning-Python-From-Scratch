
# Example usage of the decorator with arguments

def repeat(n):  # n is the number of times to repeat the function call
    def decorator(func):  # func is the original function to be decorated
        def wrapper(a):  # a is the argument to the original function
            for i in range(n):  # n is the number of times to repeat the function call
                func(a)  # calling the original function with the argument a
        return wrapper
    return decorator


@repeat(3)  # repeating the function call 3 times
def greet(name):  # name is the argument to the original function
    print(f"Hello, {name}!")  # printing the greeting message


'''   
            for i in range(7):  # n is the number of times to repeat the function call
                greet("Alice") # calling the original function with the argument "Alice" 

'''

greet("Alice")  # calling the decorated function with the argument "Alice"
