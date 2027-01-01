class Animal:
    def sound(self):
        print("animal sound ")

class Dog(Animal):
    def sound(self):
        print("barking")

d1 = Dog()
d1.sound()


