class Employee:
    def __init__(self,name,age,sal):
        self.name = name
        self.age = age
        self.sal = sal
    
    def __str__ (self):
        return f"emp name,age,sal {self.sal},{self.name},{self.age}"
    
    def __repr__(self):
        return f"name:{self.name}"
    
e1 = Employee("bhargav",27,5874890)
e2 = Employee("Ganesh",27,57964848)
e3 = Employee("chittu",28,6466855)
ls = [e1,e2,e3]
print(e1)
print(ls)

# Note : to print single object we will use str , to print group of objects 
# it will use rpr