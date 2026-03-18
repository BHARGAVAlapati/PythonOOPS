
class MyFirst:

    def __init__(self ,marks):
        self.__marks = marks
    
    @property
    def dumb(self):
        return self.__marks
    
    @dumb.setter
    def markss(self, value):
        if value<=0:
            raise ValueError("marks should not be negative")
        self.__marks = value

# here use the getter method name i.e dumb along with setter
g1 = MyFirst(79)
print(g1.dumb)
g1.markss = 100
print(g1.dumb)

