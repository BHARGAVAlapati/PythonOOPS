

class MyFirst:

    def __init__(self ,marks):
        self.__marks = marks
    
    @property

    def getter(self):
        return self.__marks
    
    
g1 = MyFirst(100)

print(g1.getter)
# print(g1.getter()) it will throw error , because of using property annotation ,
# no need to declare 

