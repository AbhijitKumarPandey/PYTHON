# Class Attributes

class Student:
    college = "Galgotias University"
    def __init__(self,name,age):
        self.name = name
        self.age = age

s1 = Student("Abhijit", 22)
s2 = Student("Ravi", 23)

print(s1.name,s1.age,s1.college)
print(s2.name,s2.age,s2.college)