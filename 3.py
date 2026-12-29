# Q3 Create a class named Mobile with the attributes brand and model. Create an object and display both values.
class Mobile:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)


m1 = Mobile("Samsung", "S24")
m1.display()
