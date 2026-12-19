from functools import reduce

# what reduce do is

# reduce comes from functools.
# It takes a function and an iterable.
# It applies the function cumulatively to the items, reducing the iterable to a single value.

numbers = [1, 2, 3, 4, 5, 6]
#         [3, 3, 4, 5, 6]
#         [6, 4, 5, 6]
#         [10, 5, 6]
#         [15, 6]
#         [21]


def sum(a, b):
    return a + b


c = reduce(sum, numbers)
print(c)
