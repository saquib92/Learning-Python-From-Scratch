# 5. Bonus Challenges

# 1. Write a program that reads a file and creates another file with all words converted to uppercase

# with open("task.txt", "r", encoding="utf-8") as f:
#     content = f.read()
#     upper_content = content.upper()

# with open("task_uppercase.txt", "w", encoding="utf-8") as f:
# f.write(upper_content)

# 2 create a script that deletes all .tmp files from the current directory using os and os.remove()

# import os

# for filename in os.listdir("."):
#     if filename.endswith(".tmp"):
#         os.remove(filename)
#         print(f"Deleted: {filename}")


# 3. Write a Python command-line tool that takes a folder name and prints the total size of all files inside it (use os.path.getsize() ).

import os
import sys


def get_total_folder_size(folder_path):
    """Return the total size in bytes for all files inside a folder."""
    total_size = 0

    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return 1

    for item in os.listdir(folder_path):
        full_path = os.path.join(folder_path, item)
        if os.path.isfile(full_path):
            total_size += os.path.getsize(full_path)

    print(f"Total size of files in '{folder_path}': {total_size} bytes")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python 05_bonus_challenge.py <folder_name>")
        sys.exit(1)

    sys.exit(get_total_folder_size(sys.argv[1]))

