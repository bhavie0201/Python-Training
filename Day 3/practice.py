#write a program to display all the files line by line from current directory with exception handling

import os
try:
    files = os.listdir()
    for line in files:
        print(line)
except Exception as err:
    print("System err",err)


#write the program to display files from the root directory

import os
try:
    files = os.listdir("/")
    for line in files:
        print(line)
except Exception as err:
    print("System err",err)


#write a program to delete all the .xlsx files from current directory
import os
import glob

xlsx_files = glob.glob("*.csv")
for file_path in xlsx_files:
    try:
        os.remove(file_path)
        print(f"Deleted: {file_path}")
    except OSError as e:
        print(f"Error deleting {file_path}: {e}")

#write a program to display all the files that are ending with .csv files from current directory

import os
import glob

csv_files = glob.glob("*.csv")
for file_path in csv_files:
    try:
        print(file_path)
    except OSError as e:
        print(f"Error finding {file_path}: {e}")

#write a script to create 10 directories in the current directory as below.

import os
base_name="directory_"
for i in range(10):
    directory_name = f"{base_name}{i}"
    try:
        os.mkdir(directory_name)
    except OSError as e:
        print(f"Error creating directory'{directory_name}':{e}")
