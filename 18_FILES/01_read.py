# f = open("error_log.txt", "r")

# content = f.read()

# print(content)

# f.close()


from pathlib import Path

file_path = Path(__file__).with_name("saquib.txt")

with file_path.open("r", encoding="utf-8") as file:  # "with" closes the file automatically after the block ends
    content = file.read()

print(content)
