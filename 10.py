#Q10. Calculate annual salary.
class Employee:
    def __init__(self, monthly_salary):
        self.monthly_salary = monthly_salary

    def annual_salary(self):
        return self.monthly_salary * 12

e = Employee(25000)

print("Annual Salary:", e.annual_salary())