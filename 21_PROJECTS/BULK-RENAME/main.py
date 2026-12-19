import os


def arrange_files(files, ext):
    files_with_ext = [file for file in files if file.endswith(ext)]
    print(files_with_ext)
    for file in files_with_ext:
        i = 1
        os.rename(file, f"photo-{i}{ext}")
        i += 1
        
        


if __name__ == "__main__":
    files = os.listdir()
    arrange_files(files, ".jpg")
