class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        if marks > 50:
            self.__marks = marks
        else:
            print("fail")

s1 = Student("vaii",90)
s1.set_marks(60)
print(s1.get_marks())

# name mangling(access private var)
#print(s1.__marks) wrong 
print(s1._Student__marks)