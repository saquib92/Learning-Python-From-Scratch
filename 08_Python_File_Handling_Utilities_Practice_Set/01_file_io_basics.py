# 1. File I/O Basics

# 1. Create a text file notes.txt using python and write Learning Python is fun!" into it.

# with open("notes.txt", "w") as f:
#     content = "Learning Python is fun!"
#     f.write(content)
#     print(content)

# 2. open notes.txt, read its content and print it to the console

with open ("notes.txt", "r") as f :
    content = f.read()
    print(f"content: {content}") 