# Instance, golbal variable


# global variable => to access global variable inside a method we have 
# to declare that variable with keyword "global" again inside the function
money = 20

def add():
    global money
    print("origional variable ",money)
    money += 2
    print("money modified gv :",money)

add()

# local variable

def subord():
    # local variable 
    a =55
    print("local variable :",a)

subord()





