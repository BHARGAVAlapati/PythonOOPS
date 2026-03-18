
class Ahha:
    def __init__(self):
        self.item = []
    
    def add (self,additem):
        self.item.append(additem)
    
    def __len__(self):
        return len(self.item)
    

a1 = Ahha()
a1.add(2)
a1.add(3)
a1.add(5)
a1.add(22)

print(len(a1))

