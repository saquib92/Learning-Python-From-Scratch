#  2. Read, Write, and Append Files

# 1 Write a program that writes three lines of text to a file task.txt

# with open("task.txt", "w") as f :
#     content='''
#     hi 
#     i am a 
#     fabulous python dev
#     '''
#     f.write(content)
    
# 2. Open task.txt in append mode and add a new line "Task Completed !"

# with open("task.txt", "a") as f :
#     appended_content = "Task Completed !"
#     f.write(appended_content)
    
# 3. Read the file and print all lines as a list using readlines()

with open("task.txt", "r", encoding="utf-8") as f:
    content = [line.strip() for line in f if line.strip()]
    print(f"content list: {content}")