# 7. Walrus Operator


#  Use the walrus operator to read input until the user enters "quit".. Print each input as it is entered.


while (data := input("Enter the inout field")):
    print(data)
    if (data == "quit"):
        break

# 2. Use the walrus operator in a list comprehension to store lengths of words from ["python", "rocks", "ai"] in a list while filtering out words shorter than 4 characters.

a = ["python", "rocks", "ai"]
lengths = [length for word in a if (length := len(word)) >= 4]
print(lengths)
