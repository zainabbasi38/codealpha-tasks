import os
import shutil


source_folder = input("Enter the source folder path: ")

destination_folder = input("Enter the destination folder path: ")

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

for file_name in os.listdir(source_folder):
    if file_name.lower().endswith(".jpg"):#img.jpg

        src_path = os.path.join(source_folder, file_name)
        dest_path = os.path.join(destination_folder, file_name)
        
        shutil.move(src_path, dest_path)
        print(f"Moved: {file_name}")

print("All JPG files moved successfully!")
