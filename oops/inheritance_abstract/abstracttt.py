from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound (self):
        pass

class Dog(Animal):
    def sound(self):
        print("barkk")

dogg = Dog()
dogg.sound()