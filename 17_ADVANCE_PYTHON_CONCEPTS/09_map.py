numbers = [2, 54, 63, 12, 3]


def square(x):
    return x * x


# newList = list(map(square, numbers))
newList = list(map(lambda x: x*x, numbers))  # using lambda
print(newList)

