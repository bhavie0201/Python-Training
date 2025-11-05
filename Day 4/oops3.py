class Employee:
    def __init__(self,name):
        self.name = name
    def displayName(self):
        print("Name:", self.name)

emp1 = Employee()
emp1.getName("rita")
emp1.displayName()

emp2 = Employee()
emp2.getName("sita")
emp2.displayName()
