# 3. Tuples and Operations on Tuples

# 1. Create a tuple coordinates = (10, 20) and print both elements.
# 2. Try to modify the tuple by setting coordinates[0] = 50 — note what happens.
# 3.Convert the tuple to a list, change its first element to 50 , and convert it back to a tuple.

coordinates = (10, 20)

print(coordinates, type(coordinates))  # printing the tuple and its type

# coordinates[0] = 50

# this will give an error because tuples are immutable, meaning their elements cannot be changed after creation.

print(coordinates)

b = list(coordinates)  # converting the tuple into a list

b[0] = 50  # changing the first element of the list

coordinates = tuple(b)  # converting the list back into a tuple

print(coordinates)  # printing the updated tuple after changing the first element
