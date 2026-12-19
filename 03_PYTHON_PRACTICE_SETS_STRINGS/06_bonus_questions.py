# 6. Bonus Questions

# !. Write a program that counts how many vowels are in a given string.

# s = "Saquib Sheikh"
# vowels = "aeiouAEIOU"

# vowels: a, e, i, o, u

# count = sum(1 for ch in s if ch in vowels)
# count = 0
# for ch in s:
#     if ch in vowels:
#         count = count + 1
# print(count)


# 2. Take a user input string and check if it is a palindrome (same forwards and backwards).

s1 = input("Enter a string\t")

if s1 == s1[0::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")
