name = input("enter the string")
d = dict()
for i in name:
    if i not in d:
        d[i] = 1
    else:
        d[i] += 1
for i in d:
    print(i,":",d[i])

