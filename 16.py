#Q16. Create three Student objects and display marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)

s1 = Student("Amit", 85)
s2 = Student("Rahul", 90)
s3 = Student("Priya", 95)

s1.display()
s2.display()
s3.display()