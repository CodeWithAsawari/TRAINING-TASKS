#Q17. Display employee with higher salary.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def higher_salary(self, e1, e2):
        if e1.salary > e2.salary:
            print("Higher Salary:", e1.name)
        else:
            print("Higher Salary:", e2.name)

e1 = Employee("Amit", 30000)
e2 = Employee("Rahul", 40000)

e1.higher_salary(e1, e2)