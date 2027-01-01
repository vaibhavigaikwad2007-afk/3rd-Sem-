class Rectangle:
    def __init__(self,length,breath):
        self.length = length
        self.breath = breath

    def area(self):
        print("area is:",self.length*self.breath)

r1 = Rectangle(10,10)
r1.area()