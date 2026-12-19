# 4. String Formatting and f-Strings

# 1 Using format() , create a sentence:
#  "My name is John and I am 25 years old."
# by passing "John" and 25 as variables.

# 2. Do the same using f-strings.


template = "My name is John and I am 25 years old."

a = "john"
a1 = 25

s = template.format(a, a1)
print(s)


# using f string

print(f"My name is {a} and I am {a1} years old.")