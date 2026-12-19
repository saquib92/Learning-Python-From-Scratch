# 5. Dictionaries and Dictionary Methods

# 1. Create a dictionary student = {"name": "John", "age": 20, "grade": "A"} and
# 1. Print the value of "name".
# 2. Change "name" and "grade".
# 3. Add a new key "city" with value "Delhi".
#
# 2. Create a dictionary of three friends and their phone numbers. Use:
# 1. keys() to get all names
# 2. values() to get all numbers
# 3. items() to loop over key-value pairs and print them

student = {"name": "John", "age": 20, "grade": "A"}

# printing the value of the "name" key in the dictionary
print(student["name"])

student["grade"] = "A+"

student["city"] = "Delhi"  # adding a new key-value pair to the dictionary

# printing the updated dictionary after changing the value of "grade" and adding "city"
print(student)

friends = {"jack": 1231231231, "jill": 3213213213, "john": 2312312312}

# printing the keys of the dictionary and its type
print(friends.keys(), type(friends.keys()))

# printing the values of the dictionary and its type
print(friends.values(), type(friends.values()))

# printing the items of the dictionary and its type
print(friends.items(), type(friends.items()))
