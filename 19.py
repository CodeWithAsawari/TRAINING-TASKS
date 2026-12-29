#Q19. Display car with highest speed.
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

c1 = Car("BMW", 200)
c2 = Car("Audi", 250)
c3 = Car("Honda", 180)

cars = [c1, c2, c3]

fastest = max(cars, key=lambda c: c.speed)

print("Fastest Car:", fastest.brand)
print("Speed:", fastest.speed)