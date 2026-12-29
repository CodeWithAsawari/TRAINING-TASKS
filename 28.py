#Q28. Car refuel and display fuel amount.
class Car:
    def __init__(self, brand, fuel):
        self.brand = brand
        self.fuel = fuel

    def refuel(self, amount):
        self.fuel += amount
        print("Fuel Added:", amount)

    def display(self):
        print("Brand:", self.brand)
        print("Current Fuel:", self.fuel)

c = Car("BMW", 20)

c.display()
c.refuel(10)
c.display()