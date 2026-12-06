from pathlib import Path
import os
from collections import deque
import hashlib
import sqlite3
from database import create_database, save_hash, get_hash

def main():
    validoption = True
    while(validoption):
        print(" ")
        printusage()
        option = input("Choose an option: ")
        if option == "1":
            directorymonitoring()
            validoption = False
        elif option == "2":
            print("Shutting down ....")
            validoption = False
        else:
            print("Invalid command")


def printusage():
    print("===== File Integrity Scanner ====")
    print(" ")
    print("1. Scan file/directory by name ")
    print("2. Exit")
    print(" ")
    print("=================================")

def directorymonitoring():
    filename = input("Please input the file/directory name to monitor: ")
    file_path = find_directory(filename)
    calculatehashesfiletree(file_path)
        

def find_directory(directory_name):
    start_path = Path.home()
    for path in start_path.rglob(directory_name):
        if path.is_dir() and path.name == directory_name:
            return path
        elif path.is_file() and path.name == directory_name:
            return path
    print("Such file/directory does not exist")
    return None

def calculatehashesfiletree(file_path):
    modifiedfiles = {}
    if (file_path.is_dir()):
        files = deque()
        files.append(file_path)
        while (len(files) != 0):
            folderfiles = files.popleft()
            for file in folderfiles.iterdir():
                if (file.is_dir()):
                    files.append(file)
                else:
                    filescan(file,modifiedfiles)
        else:
            for file in list(modifiedfiles):
                present_hash = modifiedfiles[file]
                confirmation(file,present_hash,modifiedfiles)

            for file in modifiedfiles:
                print(f"[MODIFIED FILE] ||{file.name}|| file path is: ||{file}||")

            main()
    else:
        filescan(file_path, modifiedfiles)
        if file_path in modifiedfiles:
            hash = modifiedfiles[file_path]
            confirmation(file_path,hash,modifiedfiles)

        if file_path in modifiedfiles:
            print(f"[MODIFIED FILE] ||{file_path.name}|| file path is: ||{file_path}||")
        main()

 
def confirmation(file_path, present_hash, modifiedfiles):
    cycleboolean = True
    while(cycleboolean):
        print(f"Have you changed file: {file_path.name} ? [Y/N]")
        choice1 = input("> ")
        if choice1.lower() == "y":
            print(f"Are you sure? {file_path.name}? [Y/N]")
            choice2 = input("> ")
            if choice2.lower() == "y":
                print("Securing file directories")
                save_hash(file_path, present_hash)
                modifiedfiles.pop(file_path,None)
                cycleboolean = False
            elif choice2.lower() == "n":
                print("Existing....")
                cycleboolean = False
            else:
                print("Please enter the right command")
        elif choice1.lower() == "n":
            modifiedfiles[file_path] = present_hash
            cycleboolean = False
        else:
            print("Please enter the right command")


def filescan(file_path,modifiedfiles):
    old_hash = get_hash(file_path)
    present_hash = calculate_hash(file_path)
    if old_hash == None:
        print("[NEW FILE] ", file_path.name)
        save_hash(file_path, present_hash)
    elif old_hash == present_hash:
        print("[SECURE FILE]: ", file_path.name)
    else: 
        print("[MODIFIED FILE]", file_path.name)
        modifiedfiles[file_path] = present_hash    
            
def calculate_hash(file):
    sha256 = hashlib.sha256()

    with open(file, "rb") as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            sha256.update(chunk)
        return sha256.hexdigest()



if __name__ == "__main__":
    create_database()          
    main()