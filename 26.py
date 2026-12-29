#Q26. Calculate total and average marks.
class Student:
    def __init__(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total(self):
        return self.m1 + self.m2 + self.m3

    def average(self):
        return self.total() / 3

s = Student("Asawari", 90, 85, 95)

print("Total:", s.total())
print("Average:", s.average())