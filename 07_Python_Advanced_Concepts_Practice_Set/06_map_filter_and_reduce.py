# 6. map(), filter(), and reduce()

lst = [1, 2, 3, 4, 5]

newList = [x*x*x for x in lst]

# print(f"cubes of lst list are {newList}")


lst1 = [10, 11, 12, 13, 14]


def is_even(x):
    if x/2 == 0:
        return True
    else:
        False  # noqa: B018


filtered_list = list(filter(is_even, lst1))
filtered_list1 = list(filter(lambda x: x/2 == 0, lst1))
print(f"first list {filtered_list}")
print(f"second list {filtered_list1}")
