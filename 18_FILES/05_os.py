import os

a = os.listdir("dir")
print(a)
print(os.getcwd())
print(os.path.exists("saquib.txt"))
print(os.path.exists("John Doe.txt"))
os.remove("error_log.txt")
# os.rmdir("dir")