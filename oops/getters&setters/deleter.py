class Mypedia:

    def __init__(self , marks):
        self.__marks = marks

    @property
    def dumb(self):
        return self.__marks
    
    @dumb.deleter
    def dumb(self):
        del self.__marks

my=Mypedia(560)
print(my.dumb)
del my.dumb
#print(my.dumb)

