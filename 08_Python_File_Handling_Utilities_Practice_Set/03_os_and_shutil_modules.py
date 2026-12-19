# 3. OS and Shutil Modules

# 1. Use the os module to:
#    1. Print the current working directory
#    2. List all files and folders in the current director
#    3. Create a new folder my_folder

import os
import shutil

# a = os.getcwd()
# print(f"current working directory: {a}")
# print(
#     f"all files and folder: {os.listdir('08_Python_File_Handling_&_Utilities_Practice_Set')}"
# )
# os.makedirs("my_folder", exist_ok=True)


# import os

# 2. Use the shutil module to:
#    1. copy file from one folder to another
#    2. move a file to a new folder
#    3. delete a file (careful: irreversible!)

target_folder = os.path.join(os.getcwd(), "08_Python_File_Handling_&_Utilities_Practice_Set")
os.makedirs(target_folder, exist_ok=True)

dest_path = os.path.join(target_folder, "tasks.txt")
shutil.copy("task.txt", "tasks.txt")
shutil.move("tasks.txt", dest_path)
print("Copied task.txt to tasks.txt and moved tasks.txt into the target folder.")
# Delete the moved file if you want to clean up after the example:
# os.remove(dest_path)
