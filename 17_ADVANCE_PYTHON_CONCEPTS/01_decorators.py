
def decorator(func):
    def wrapper():
        print("Before the function is called.")
        func()
        print("After the function is called.")
    return wrapper


# def say_hello():
#     print("Hello, World!")


# f = decorator(say_hello)
# f()  # calling the wrapper function which calls the original function


# or

@decorator
def say_hello():
    print("Hello, World!")


say_hello()  # calling the decorated function which calls the wrapper function
