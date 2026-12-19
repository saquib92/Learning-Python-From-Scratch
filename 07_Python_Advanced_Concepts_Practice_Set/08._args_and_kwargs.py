# 8. *args and **kwargs

# Write a function sum_all(*args) that accepts any number of integers and returns their sum.

# def sum_all(*args):
#     print(args)
#     total = 0
#     for item in args:
#         total += item
#     return total


# print(sum(324, 2, 7))

# 2. Write a function print_details(**kwargs) that prints key-value pairs passed as arguments, for example:

def print_details(**kwargs):
    for item, value in kwargs.items():
        print(f"{item}: {value}")


print_details(name="Alice", age=25, city="Delhi")
