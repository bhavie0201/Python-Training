#case1: if languages.txt is not existing.. it gets created
#case2: if languages.txt exists... it will overwrite the existing content

fobj = open("languages.txt","w")

fobj.write("python\n")
fobj.write("unix\n")

lang = input("enter any language")
fobj.write(lang+"\n")

for val in range(1,10):
    fobj.write(str(val) + "\n")

fobj.close()