import shutil
import os   
import zipfile  # All imports from lecture 15

# In this task, a Python script was developed to automate the creation and organization of
# a folder structure based on user input. The program first checks if the folder exists,
# deletes it if necessary, and recreates the required subfolders and files. It then renames
# all files in the "docs" folder to lowercase, keeping the .txt unchanged.
# Finally, it creates five backup zip archives of the "docs" folder. This solution ensures
# efficient file management and backup operations.
# # Lecture 10 for all python basics

# Function to create the folder and more folders inside
def create_folders(base_folder):
    # If the folder exists, delete and remake it
    if os.path.exists(base_folder): # os.path.exists from lecture 14
        shutil.rmtree(base_folder)  # shutil.rmtree from lecture 15
    os.makedirs(base_folder)    # os.makedirs from lecture 14

    # Create "store" and "keeping" folders
    store_path = os.path.join(base_folder, "store") # os.path.join() from lecture 14
    keeping_path = os.path.join(base_folder, "keeping")
    os.makedirs(store_path)
    os.makedirs(keeping_path)

    # Create "pics", "docs", and "movie" inside "keeping"
    pics_path = os.path.join(keeping_path, "pics")
    docs_path = os.path.join(keeping_path, "docs")
    movie_path = os.path.join(keeping_path, "movie")
    os.makedirs(pics_path)
    os.makedirs(docs_path)

    # Create 5 files in "docs" with some sample content
    file_names = ["HUNTING.txt", "GAMES.txt", "WHEEL.txt", "ARROW.txt", "CROSSBAR.txt"] # lists from lecture 13
    for file_name in file_names:    # for loop from lecture 13
        with open(os.path.join(docs_path, file_name), "w") as f:
            f.write(f"This is the content of {file_name}.") # writing to file from lecture 13

    # Create two subfolders "work" and "play" inside "docs"
    work_path = os.path.join(docs_path, "work")
    play_path = os.path.join(docs_path, "play")
    os.makedirs(work_path)
    os.makedirs(play_path)

# Function to rename all files in "docs" to lowercase
def rename_files(docs_path):
    if os.path.exists(docs_path):
        for item in os.listdir(docs_path):  # os.listdir from lecture 14
            item_path = os.path.join(docs_path, item)
            if os.path.isfile(item_path):   # os.path.isfile from lecture 14
                # Rename file to lowercase, keep .txt unchanged
                root, ext = os.path.splitext(item)  # os.path.splitext() from https://www.geeksforgeeks.org/python-os-path-splitext-method/
                new_name = root.lower() + ext # lower() from lecture 16
                new_path = os.path.join(docs_path, new_name)
                os.rename(item_path, new_path)  # os.rename from https://www.geeksforgeeks.org/python-os-rename-method/

# Function to archive "docs" folder and create 5 backup zip files
def archived_backups(docs_path, store_path):
    for i in range(1, 6):
        backup_name = os.path.join(store_path, f"docs_backup_{i}.zip")
        with zipfile.ZipFile(backup_name, 'w') as zipf: #zipfile.Zipfile() from lecture 15
            # Goes through all the files in "docs" and zips them
            for foldername, subfolders, filenames in os.walk(docs_path):    # os.walk() from lecture 15
                for filename in filenames:
                    file_path = os.path.join(foldername, filename)
                    arc_name = os.path.relpath(file_path, docs_path)
                    zipf.write(file_path, arc_name)


def main():
    # Ask user for main folder name
    base_folder = input("Enter the name of the main folder : ")
    create_folders(base_folder)

    # Define paths
    docs_path = os.path.join(base_folder, "keeping", "docs")
    rename_files(docs_path)
    
    store_path = os.path.join(base_folder, "store")
    archived_backups(docs_path, store_path)

    # Output contents of "store" folder
    print("\nContents of the 'store' folder:")
    for item in os.listdir(store_path):
        print(item)
        
    # Output contents of the first backup archive
    backup_file = os.path.join(store_path, "docs_backup_1.zip")
    print(f"\nContents of {backup_file}:")
    with zipfile.ZipFile(backup_file, 'r') as zipf:
        zipf.printdir()

if __name__ == "__main__":
    main()
