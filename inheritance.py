#inheritance
#child class gets the properties of parent class
#parent class
#child class
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    pass

d = Dog()
d.speak()

