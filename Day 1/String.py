name = "python programming"
print(name)
print("I love", name)
print(name[0])
print(name[1])
print(name[0:10])
print(name[0:18])
print(name[0:18:1])
print(name[0:18:2])
print(name[::])
print(name[:])
print(name[4:10:2])
print(name[-1])
print(name[-5:-1])
print(name[::-1])
dict.
print(name.capitalize()) # capitalize the first aplhabet of the string
print(name.title()) # capitalize the frist aplhabet of every word in string
print(name.upper) 
print(name.isupper())
print(name.lower())
print(name.islower())
print(name.isalpha())
print(name.isalnum())
print(name.split())
print(name.replace("python","java"))
print(name.count("p"))
print(name.count("program"))
print(name.find("pro")) #if found return index & if not found return -1


string = "I love {} and {}"
print(string.format("Bangalore", "Indore"))
print(string.format("Java", "Python"))

#using f-string 

fCity = "Indore"
sCity = "Bangalore"
print(f"I love {fCity} and {sCity}")


name = " Bhavesh  "
print(len(name))
print(name.strip())#remove blank spaces before and after
print(name.lstrip())#remove blank spaces at left
print(name.rstrip())#remove blank spaces at right

name = "Bhavesh Ghanshani"
print(name.split()) #split the spaces on the basis of space by default and convert to a list
alist = ["python","java"]
print(" ".join(alist)) #convert list to string

