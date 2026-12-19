marks = {"harry": 34, "jack": 45, "lily": 94}

# printing the keys of the dictionary and its type
print(marks.keys(), type(marks.keys()))

# printing the values of the dictionary and its type
print(marks.values(), type(marks.values()))

# marks.clear()  # clearing all the items in the dictionary

# removing the key "jack" and its associated value from the dictionary
marks.pop("jack")

print(marks)  # printing the updated dictionary after removing "jack"
