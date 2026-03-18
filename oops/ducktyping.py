class Dog:
    def speak(self):
        print("dog barks")

class cat:
    def speak(self):
        print("cat mew")

class robot:
    def speak(self):
        print("robot beep bop")

def make_it_speak(object):
    object.speak()

d = Dog()
c= cat()
r = robot()

for i in [d,c,r]:
    make_it_speak(i)