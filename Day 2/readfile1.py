#method 1: reading file line by line
with open("/Users/bghansha/Python Training/Day 2/customers.txt","r") as fobj:
    for line in fobj:
        print(line.strip())


#method 2: reading using fobj.read()
#not suggested for larger files as it reads the whole file in one go so more memory is going to be used
with open("/Users/bghansha/Python Training/Day 2/customers.txt","r") as fobj:
    print(fobj.read())


#method 3: using fobj.readlines()
#output is a list

with open("/Users/bghansha/Python Training/Day 2/customers.txt","r") as fobj:
    print(fobj.readlines())

# method 4: using csv library
import csv  #builtin library
with open("/Users/bghansha/Python Training/Day 2/customers.txt","r") as fobj:
    #converting file object to csv object
    reader = csv.reader(fobj)
    #each line will be converted to list automatically
    for line in reader:
        print(line)


# method 5: using pandas
import pandas as pd
df = pd.read_csv("/Users/bghansha/Python Training/Day 2/customer.txt")
print(df)