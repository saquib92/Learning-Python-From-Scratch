import re

# Reffer REGEXR.com for more information on regular expressions

text = "This quick brown fox jumps over the lazy dog, The brown is a color."
# search for pattern "brown" in the text and return the first occurrence
# match = re.search("brown", text)
# print(match)
# if match:
#     print("Match found!")
#     print("Start index:", match.start())
#     print("End index:", match.end())


# find all occurrences of the pattern "brown" in the text
# match = re.findall("the", text, re.IGNORECASE)  # case insensitive search
# print("Matches:", match)


new_text = re.sub("brown", "red", text)  # replace all occurrences of "brown" with "red"
print("Original text:", new_text)