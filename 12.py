#Q12. Laptop class with brand, RAM and price.
class Laptop:
    def __init__(self, brand, ram, price):
        self.brand = brand
        self.ram = ram
        self.price = price

    def display(self):
        print(self.brand, self.ram, self.price)

l1 = Laptop("HP", "8GB", 45000)
l2 = Laptop("Dell", "16GB", 60000)

l1.display()
l2.display()