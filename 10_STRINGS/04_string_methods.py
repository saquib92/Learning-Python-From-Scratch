name = "Saquib"  # strings are immutable

# name[0] = "d" # you cannot do this, you will get runtime error

a = len(name)

# print(a)

s = "hello world"

b = len(s)

# print(s.upper(), s)
# print(s.lower(), s)
# print(s.capitalize(), s)
# print(s.title(), s)

# Removing Whitespace

# text = " \nhello world  "
# print(text.strip())  # Output: "hello world"  removes leading and trailing whitespaces from a string
# print(text.lstrip()) # Output: "hello world  "
# print(text.rstrip()) # Output: "  hello world"


# Finding and Replacing

# text = "Python is fun"
# print(text.find("is"))   # Output: 7
# print(text.replace("fun", "awesome"))  # Output: "Python is awesome"


# Splitting and Joining

# text = "Apples, Bananas, Pineapples"
# print(text.split(","))   # output ['Apples', ' Bananas', ' Pineapples']
# print(",".join(['Apples', ' Bananas', ' Pineapples']))  # output Apples, Bananas, Pineapples

# Checking String Properties

text = "Python123"
print(text.isalpha())  # Output: False
print(text.isdigit())  # Output: False
print(text.isalnum())  # Output: True
print(text.isspace())  # Output: False