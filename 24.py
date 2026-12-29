#Q24. Calculate employee total salary
class Employee:
    def __init__(self, name, basic, allowance):
        self.name = name
        self.basic = basic
        self.allowance = allowance

    def total_salary(self):
        total = self.basic + self.allowance
        print("Name:", self.name)
        print("Total Salary:", total)

e = Employee("Rahul", 20000, 5000)
e.total_salary()