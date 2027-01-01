# defaut constructor 
class A():
    def __init__(self):
        self.name = "vaii"
c1 = A()
print(c1.name)

# parameterized constructor
class B():
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
    def display(self):
        print(self.name,self.surname)
b1 = B("vaii","gaikwad")
b1.display()

# construction inheritance uske liye super method lagega
class C():
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
    def display(self):
        print(self.name,self.surname)
class D(C):                            # class D(C):
    pass                               #     def __init__(self,sound,name,surname):
d1 = D("vaii","gaikwad")               #          super.__init__(name,surname)        
d1.display()                           #          self.sound = sound
                                       #

                                       