# 2. String Slicing and Indexing

# 1. Given text = "Python Programming" , do the following:

#     P   y   t   h   o   n          _         P      r   o   g    r    a    m    m    i    n    g
#     0   1   2   3   4   5          6         7      8   9   10   11   12   13   14   15   16   17
#   -18  -17 -16 -15 -14 -13        -12       -11   -10  -9   -8   -7   -6   -5   -4   -3   -2   -1

# 1. Print the first 6 characters 
# 2. Print the last 6 characters
# 3. Print every second character from the string 


text = "Python Programming"
# print(len(text))
# print(text[0:6])
# print(text[-6:]) # Print the last 6 characters 
# print(text[::2])  # Print every second character from the string


# 2 Reverse the string text using slicing
# start = end of string
# stop = beginning of string
# step = -1
# gives the whole reversed string

print(text[::-1])