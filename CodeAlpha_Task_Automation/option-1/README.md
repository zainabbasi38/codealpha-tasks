# 📂 JPG File Mover (Python)
This task is assigned by code alpha as a python developer.     
This Python script automatically moves all .jpg files from a source folder to a destination folder.
It uses Python’s built-in os and shutil modules to handle file operations safely.

This is a useful task for file organization, automation, and beginners learning file handling.

## ✅ Features
 
- Asks user for source and destination folder paths

- Creates destination folder automatically if it doesn't exist

- Detects .jpg files (case-insensitive)

- Moves each JPG file to the destination folder

- Prints the name of each moved file

- Simple and beginner-friendly

## 🧠 Key Concepts Used

- os.listdir() — listing files

- os.path.join() — joining paths safely

- os.makedirs() — creating folders

- shutil.move() — moving files

- File extensions & string handling

## 🛠️ How It Works

- User enters the source folder path

- User enters the destination folder path

- Program checks if destination exists

- If not → creates it

- Scans the source folder for .jpg files

- Moves each .jpg file to destination

- Prints confirmation after each move