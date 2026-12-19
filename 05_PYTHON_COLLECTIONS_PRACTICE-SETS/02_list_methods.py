# 2. List Methods

# Start with numbers = [5, 2, 9, 1, 7] and do the following:
# 1. Sort the list in ascending order.
# 2. Append the number 10 to the list.
# 3. Remove the number 2 from the list.

numbers = [5, 2, 9, 1, 7]

print(numbers.sort())  # sorts the list in ascending order

numbers.append(10)  # adds 10 to the end of the list

numbers.remove(2)  # removes the number 2 from the list

print(numbers)  # printing the updated list after appending 10

# 2. Create a list names = ["Alice", "Bob", "Charlie"] and use the insert() method to add "David" at index 1.

names = ["Alice", "Bob", "Charlie"]

names.insert(1, "David")  # inserts "David" at index 1

print(names)  # printing the updated list after inserting "David"
