# python don't support method overloading , it supports method over riding

class Vehicle:
    def move(self):
        print("vehicle moves")

class Bike(Vehicle):
    def move(self):
        print("bike moves")

class Jeep(Vehicle):
    def move(self):
        print("jeep moves")
    
for i in [Bike(),Jeep()]:
    i.move()
    

# it always print child method values , by default. here it runtime polymorphysim
# i.e method overriding