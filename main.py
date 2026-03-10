# This program organizes files in the current directory based on their extension.
import os

def file_organizer(files,ext):
    for file in files:
        if file.endswith(ext):
            if not os.path.exists(ext):
                os.mkdir(ext)
            os.rename(file, os.path.join(ext, file))#move the file to the new folder




if __name__ == "__main__":
    files = os.listdir()
    ext = input("Enter the extension of the files you want to organize: ")
    file_organizer(files,ext)