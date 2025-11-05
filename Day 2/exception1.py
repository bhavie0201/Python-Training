try:
    with open("customers.txt") as file:
        print(file.read())
except Exception as err:
    print("System err:", err) #base class exception


try:
    with open("customers.txt") as file:
        print(file.read)
except TypeError as err:
    print(err)
except ValueError as err:
    print(err)
except (IndexError, KeyError) as err:
    print(err)
except Exception as err:
    print("system err:", err)