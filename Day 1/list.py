sen = ["hello world", "hello python", "data world"]
l = len(sen)
sun = []
for i in range(l):
    sun.extend(sen[i].split())
print(sun)