aset = {10,10,20,20,30,30}
bset = {30,40,50,30,40,50}

print(aset.union(bset))
print(aset.intersection(bset))
print(aset.difference(bset))
print(bset.difference(aset))
print(aset.issubset(bset))

aset.add(40)
print(aset)