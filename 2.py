#Q2 Create a class named Car. Create two objects and print a different car name for each object.
class Car:
    def display(self, name):
        print("Car Name:", name)

c1 = Car()
c2 = Car()

c1.display("BMW")
c2.display("Audi")