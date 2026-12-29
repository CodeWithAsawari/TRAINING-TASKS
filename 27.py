#Q27. Apply discount to product price.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def discount(self, percentage):
        discount_amount = self.price * percentage / 100
        final_price = self.price - discount_amount
        return final_price

p = Product("Laptop", 50000)

print("Final Price:", p.discount(10))