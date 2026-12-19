# 3. Lambda Functions

# 1. Write a lambda function that adds two numbers and test it


def sum(a, b): return a+b  # noqa: E731

print(sum(1, 2))

# 2. Create a list [1, 2, 3, 4, 5] and use map() with a lambda function to get their squares.

l1 = [1, 2, 3, 4, 5]

square = lambda x : x * x  # noqa: E731

print(square(3))
squares = list(map(lambda x: x * x, l1))
print(squares)