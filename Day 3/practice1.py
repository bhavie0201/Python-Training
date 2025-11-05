#display current working directory
import os
print(os.getcwd())

#display login name
import os
print(os.getlogin())

#display all enviornment variables
import os
file = os.environ
for inm in file:
    print(inm)

#display today's date
import datetime
print(datetime.datetime.now())

#display may months calendar
import calendar
print(calendar.month(2026,1))

#display the modified time of employees.csv file

import os, datetime
try:
    timeStamp = os.path.getmtime("Day 2/employee.csv")
    modificationTime = datetime.datetime.fromtimestamp(timeStamp)
    print(modificationTime)

except FileNotFoundError:
    print("Error: File not Found")

#display current process id
import os
print(os.getpid())
print(os.getppid())

#display all .py files and its size in bytes

import os
try:
    for item in os.listdir('.'):
        if item.endswith('.py') and os.path.isfile(item):
            fileSize = os.path.getsize(item)
            print(f"{item}: {fileSize} bytes")

except OSError as err:
    print(f"Error accessing directory:{err}")
