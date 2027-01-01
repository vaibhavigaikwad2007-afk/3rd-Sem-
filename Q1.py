class Student:
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no

    def display(self):
        print("name and rollno is:",self.name,self.roll_no)

s1 = Student("Vaii",43)
s2 = Student("riya",33)
s1.display()
s2.display()