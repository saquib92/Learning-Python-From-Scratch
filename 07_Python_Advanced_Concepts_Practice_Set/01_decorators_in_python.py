# 1. Decorators in Python

import time

# . Write a decorator logger that prints "Function is being called" before the function runs. Use it to decorate a function say_hello() that prints "Hello!"


def decorator(func):
    def wrapper():
        print("Function is being called")
        func()
    return wrapper


@decorator
def say_hello():
    print("Hello!")


say_hello()


# 2. Write a decorator timer that calculates how long a function takes to execute. Test it with a function that sums numbers from 1 to 1,000,000.


def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Execution time: {end - start:.6f} seconds")
        return result
    return wrapper


@timer_decorator
def sum_of_no():
    total = 0
    for i in range(1, 1000001):
        total += i
    return total


print(sum_of_no())
