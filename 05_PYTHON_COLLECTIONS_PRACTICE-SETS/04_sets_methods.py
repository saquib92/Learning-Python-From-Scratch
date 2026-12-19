# 4. Sets and Set Methods
# 1. Create a set my_set = {1, 2, 3, 3, 4} and print it. (What happens to duplicate 3?)
# 2. Add 5 to the set, remove 2 , and check if 4 is in the set
# 3. Create two sets:
# 1. a = {1, 2, 3}
# 2. b = {3, 4, 5}
# Find their:
# 1. Union
# 2. Intersection
# 3. Difference (a - b)

my_set = {1, 2, 3, 3, 4}

print(my_set)  # prints the set, duplicates are removed

my_set.add(5)  # adds an element to the set

my_set.remove(2)  # removes an element from the set

# checks if an element is in the set, returns True or False
print(my_set.__contains__(4))

print(my_set)  # prints the updated set after adding and removing elements


a = {1, 2, 3}

b = {3, 4, 5}

print(a.union(b))  # prints the union of sets a and b

print(a.intersection(b))  # prints the intersection of sets a and b

# prints the difference of sets a and b (elements in a but not in b)
print(a.difference(b))

# If you want to print elements that are in b but not in a, use:
# print(b.difference(a)) output: {4, 5}
