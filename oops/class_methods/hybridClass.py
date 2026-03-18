
class Hybrid:
    men_count = 0

    def __init__(self, name):
        Hybrid.men_count = Hybrid.men_count +1
        self.name = name

    def show_names(self):
        print(self.name , Hybrid.men_count)

  # Note : without using cls , we can access class vaiable using directly class name

hybObj = Hybrid("Bhargav")
hybObj.show_names()
hybObj = Hybrid("Nanna")
hybObj.show_names()