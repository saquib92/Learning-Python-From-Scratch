# 6. Bonus Challenges

# 1. Write a program that takes a list of numbers and removes all duplicates using a set.

# def rmv_duplicates(list):
#     return set(list)  # converting the list into a set to remove duplicates


# duplicate_list = [1, 2, 3, 4, 5, 1, 2]

# # prints the set of unique elements from the list
# print(rmv_duplicates(duplicate_list))


# products = {"pen": 10, "pencil": 5, "eraser": 3}


# def highest_price_product(set):
# returns the product with the highest price
# using the max() function with the key argument to find the product with the highest price
# return max(set, key=set.get)


# prints the product with the highest price
# print(highest_price_product(products))

# 3. Write a program that merges two dictionaries into one.

# Example dictionaries (note overlapping key 'b')
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 20, "d": 4}

# Method 1: dictionary unpacking (Python 3.5+)
merged_unpacking = {**dict1, **dict2}
print("Merged with unpacking:", merged_unpacking)

# Method 2: copy + update (preserves original dict1)
merged_update = dict1.copy()
merged_update.update(dict2)
print("Merged with update():", merged_update)

# Both methods result in dict2's values taking precedence for duplicate keys.