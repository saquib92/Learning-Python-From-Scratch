# instead of variable, obj or list we can use *args but it will be used as tuples of all the values passed to sum


def sum(*args):
    print(args)
    total = 0
    for item in args:
        total += item
    return total


print(sum(324, 2, 7))
