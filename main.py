from pathlib import Path
import os
from collections import deque
import hashlib
import sqlite3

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
            print("Monitoring single file...")
            validoption = False
        elif option == "3": 
            print("Viewing scan history....")
            validoption = False
        elif option == "4":
            print("Shutting down ....")
            validoption = False
        else:
            print("Invalid command")






def printusage():
    print("===== File Integrity Scanner ====")
    print("1. Monitor directory")
    print("2. Monitor single file")
    print("3. View scan history")
    print("4. Exit")
    print("=================================")

def directorymonitoring():
    filename = input("Please input the file name to monitor: ")
    file_path = find_directory(filename)
    print(file_path)
    files = deque()
    files.append(file_path)
    print(files)
    print(filename)
    print("looking through the files")
    if (file_path.is_dir()):
        calculatehashesfiletree(files)

def find_directory(directory_name):
    start_path = Path.home()

    for path in start_path.rglob(directory_name):
        if path.is_dir() and path.name == directory_name:
            return path

    return None

def calculatehashesfiletree(files):
    while (len(files) != 0):
        folderfiles = files.popleft()
        print(folderfiles)
        for file in folderfiles.iterdir():
            if (file.is_dir()):
                files.append(file)
            else:
                hash = calculate_hash(file)
                



def calculate_hash(file):
    sha256 = hashlib.sha256()

    with open(file, "rb") as f:
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            sha256.update(chunk)
        return sha256.hexdigest()
                




main()