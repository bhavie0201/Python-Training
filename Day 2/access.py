# Program to count total number of columns and lines in a file 

# Open the file in read mode
with open("/Users/bghansha/Python Training/Day 2/employee.csv", "r") as file:
    lines = file.readlines()

# Count total lines
total_lines = len(lines)

# Count total columns (from first line)
if total_lines > 0:
    total_columns = len(lines[0].strip().split(","))
else:
    total_columns = 0

# Display results
print("Total number of columns in file =", total_columns)
print("Total number of lines in file =", total_lines)


unique_workclasses = set()


with open("/Users/bghansha/Python Training/Day 2/employee.csv", "r") as file:
    next(file)  # skip header
    for line in file:
        columns = line.strip().split(",")
        if len(columns) > 1:
            workclass = columns[1].strip()
            if workclass:  # avoid empty values
                unique_workclasses.add(workclass)


print("Unique work classes:\n")
for work in unique_workclasses:
    print(work)