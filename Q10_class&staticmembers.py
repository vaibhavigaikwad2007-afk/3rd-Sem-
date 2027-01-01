class Student:
    count = 10
    def __init__(self,name,clas):
        self.name = name
        self.clas = clas 
    #intance method jo self sse call hota 
    def display(self):
         return self.name,self.clas,Student.count

s1 = Student("vaii",12)
print(s1.display())

#static method jiske liye obj nhi lagta obj nhi tho self bhi nhi

class A:
    @staticmethod
    def display(name):
        return name

print(A.display("vaii"))