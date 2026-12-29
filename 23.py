#Q22. ShoppingCart and calculate bill.
class ShoppingCart:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def bill(self):
        total = self.price * self.quantity
        print("Product:", self.name)
        print("Total Bill:", total)

s = ShoppingCart("Shirt", 500, 3)
s.bill()