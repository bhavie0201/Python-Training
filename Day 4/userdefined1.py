## fixed arguments
def display(a,b):
    c = a + b
    return c
total = display(10,20)
print(total)

# default argument
def display(a=0, b=0, c=0, d=0):
    print(a,b,c,d)

display() #will show error
display(10) #will show error
display(10,20) #will show error
display(10,20,30) #will show error
display(10,20,30,40) #will print

#keyword arguements
def display(c,a,b):
    print(a,b,c)

display(b=20,a=10,c=30)

#variable length arguements
#in python if any object begins with * .... it is treated as tuple

def display(*args):
    print(args)

display(10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160)

def displayinfo(**kwargs);
    for key,value in kwargs.items():
        print(key,value)

displayinfo(chap1 = 10, chap2 = 20)