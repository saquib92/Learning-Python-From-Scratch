# 2. Function Arguments & Return Values


# 1. . Write a function full_name(first, last) that 
# takes first name and last name as parameters 
# and returns a single string in the format "First Last"

def full_name(first, last):
    fullName = print(first, "", last)
    return fullName

full_name("Saquib", "Sheikh")
    
# 2. . 1. Write a function a rectangle. 
# Test it by calling the function with: 
# Both calculate_area(length, width=10) 
# that returns the area of length and  
# Only width length (use default width
    
def area_of_rectangle(length, width = 10):
    area = length * width
    return area

print(area_of_rectangle(20))