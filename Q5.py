class Animal:
    def sound(self):
        print("animal sound ")

class Dog(Animal):
    def sound(self):
        print("barking")

class Cat(Animal):
    def sound(self):
        print("meow")

class Cow(Animal):
    def sound(self):
        print("moo")

d1 = Dog()
c1 = Cat()
s1 = Cow()
d1.sound()
c1.sound()
s1.sound()
