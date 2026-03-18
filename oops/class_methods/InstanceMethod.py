
a= "bhargav" # global variable
b = "hyd"    # global variable  , to modify it inside class function 
             # we need to use keyword global   
class Shaft:
    x=5 # class variable
    def display(self):
        global b
        print(b)
        b = "chennai"
        print(f"value of x is : {self.x}") # it can access class variable , can't modify
        print(a)
        print("b :", b)

obj = Shaft()
obj.display()
# Instance method

class Car:
    def __init__(self,brand,speed):
       self.brand = brand
       self.speed = speed           # instance variable
    
    def show_details(self):         # instance
       print("brand is :",self.brand ,"speed is :",self.speed)

    def accelerate(self, increase):
       self.speed = self.speed + increase
       print ("accelerated speed", self.speed)
       
# Create object
car1 = Car("Tesla", 120)
car1.show_details()
car1.accelerate(30)
car1.accelerate(30)