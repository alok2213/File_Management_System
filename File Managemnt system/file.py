import os
import shutil
def create_directory(path):
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Directory '{path}' created.")
    else:
        print("Directory already exists.")
def list_contents(path):
    for item in os.listdir(path):
        print(item)
def copy_file(src, dest):
    shutil.copy(src, dest)
    print(f"Copied {src} to {dest}")
def move_file(src, dest):
    shutil.move(src, dest)
    print(f"Moved {src} to {dest}")
def delete_file(path):
    if os.path.exists(path):
        os.remove(path)
        print(f"Deleted {path}")
    else:
        print("File not found.")
def delete_folder(path):
    if os.path.exists(path):
        shutil.rmtree(path)
        print(f"Deleted folder {path}")
    else:
        print("Folder not found.")
def menu():
    print("\nFile Management System")
    print("1. Create Directory")
    print("2. List Contents")
    print("3. Copy File")
    print("4. Move File")
    print("5. Delete File")
    print("6. Delete Folder")
    print("7. Exit")
while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        path = input("Enter directory path: ")
        create_directory(path)
    elif choice == "2":
        path = input("Enter path: ")
        list_contents(path)
    elif choice == "3":
        src = input("Enter file path : ")
        dest = input("Enter destination: ")
        copy_file(src, dest)
    elif choice == "4":
        src = input("Enter file path : ")
        dest = input("Enter destination: ")
        move_file(src, dest)
    elif choice == "5":
        path = input("Enter file path: ")
        delete_file(path)
    elif choice == "6":
        path = input("Enter folder path: ")
        delete_folder(path)
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again.")