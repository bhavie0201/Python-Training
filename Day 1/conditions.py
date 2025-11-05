#Check substring found or not
name = "python programming"
if name.find("pro") != -1:
    print("Substring Found")
else:
    print("Substring not found")

#OR

if "pro" in name:
    print("Substring Found")
else:
    print("Substring not found")