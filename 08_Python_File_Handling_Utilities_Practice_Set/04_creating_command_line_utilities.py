# 4. Creating Command Line Utilities

# 1.Write a small script count_lines.py that takes a filename as input and prints how many lines are in the file. Example usage

# python count_lines.py tasks.txt
# # Output: Number of lines: 4

import argparse

# parser = argparse.ArgumentParser(description="Count lines in a file")
# parser.add_argument("filename", help="Path to the file to count lines")
# args = parser.parse_args()

# try:
#     with open(args.filename, "r", encoding="utf-8") as f:
#         lines = f.readlines()
#     print(f"Number of lines: {len(lines)}")
# except FileNotFoundError:
#     print(f"Error: file not found: {args.filename}")
# except PermissionError:
#     print(f"Error: permission denied: {args.filename}")


# 2. Write a command-line utility search_word.py that takes two arguments:
# A filename
# A word to search and prints how many times the word appears in the file.


parser1 = argparse.ArgumentParser(description="Search Word")
parser1.add_argument("filename", help="Enter path to the file")
parser1.add_argument("word", help="Enter a word to search in the file")
args = parser1.parse_args()

try:
    with open(args.filename, "r", encoding="utf-8") as f:
        content = f.read().lower()
        target = args.word.lower()
        words = content.split()
        count = words.count(target)
    print(f"'{args.word}' appears {count} times in {args.filename}")
except FileNotFoundError:
    print(f"Error: file not found: {args.filename}")
except PermissionError:
    print(f"Error: permission denied: {args.filename}")
except UnicodeDecodeError as e:
    print(f"Error decoding file: {e}")
except OSError as e:
    print(f"OS error: {e}")
