#Q11. Person class with name and age.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

p = Person("Asawari", 21)
p.display()