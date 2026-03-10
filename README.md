# Automatic File Organizer

This project is a simple Python automation script that organizes files in a directory based on their file extension.

The program scans the current directory, identifies files with a specified extension, and moves them into a folder named after that extension.

## Features

- Organizes files automatically based on extension
- Creates folders dynamically if they do not exist
- Simple command-line interface
- Useful for cleaning up messy directories

## Technologies Used

- Python
- Built-in `os` module

## How It Works

1. The program reads all files in the current directory.
2. The user enters a file extension (example: `.pdf`, `.jpg`, `.txt`).
3. The script checks each file to see if it matches the extension.
4. If a match is found:
   - A folder with that extension name is created (if it doesn't exist).
   - The file is moved into that folder.

