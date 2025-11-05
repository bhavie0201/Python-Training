import csv
with open("/Users/bghansha/Python Training/Day 2/employee.csv") as file:
    header = file.readline().split(",")
    print("Total no. of columns", len(header))
    print("Total no. of rows", len(file.readlines()))

import csv
workset = set()          
with open("/Users/bghansha/Python Training/Day 2/employee.csv") as file:
    header = file.readline()
    #converting file object to csv object
    reader = csv.reader(file)
    for line in reader:
        workclass = line[1]
        workset.add(workclass)
    #print(workset)
    for work in workset:
        print(work)

import csv
workset = set()
mcount =0
fcount = 0
with open("/Users/bghansha/Python Training/Day 2/employee.csv") as file:
    header = file.readline()
    # converting file object to csv object
    reader = csv.reader(file)
    for line in reader:
        gender = line[9].strip()
        if gender == "Male":
            mcount+=1
        elif gender == "Female":
            fcount+=1
    print("Total male count", mcount)
    print("Total female count:",fcount)
