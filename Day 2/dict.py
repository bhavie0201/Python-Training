book = {"chap1":10,"chap2":20,"chap3":30}


book.pop("chap1") #chap1-10 will be removed from the dictionary

book.popitem() #last inserted key-value will be removed

# combining two dictionaries
book = {"chap1":10,"chap2":20}
newbook = {"chap3":30,"chap4":40}
finalbook = {**book,**newbook}
book.update(newbook)
print(book)



