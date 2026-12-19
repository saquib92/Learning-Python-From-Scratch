s = {34, 23, 1, 3, 22}

print(s, type(s))  # printing the set and its type

s.add(12)  # adding an element to the set
s.add(23)  # adding a duplicate element to the set, which will not be added because sets do not allow duplicates
s.add(233)  # adding another element to the set
s.remove(1)  # removing an element from the set
print(s)  # printing the updated set after adding elements


# s.remove(100)  # trying to remove an element that is not in the set, which will raise a KeyError

s.discard(100)  # trying to discard an element that is not in the set, which will not raise an error