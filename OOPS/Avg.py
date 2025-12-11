class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum = sum+val
        print("hi",self.name,"Your avg score is:", sum/3)

s1 = Student("Tony Stark", [99,98,77])
s1.get_avg() 

s1.name = "Abhay"
s1.get_avg()