#Q22. Temperature conversion.
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        f = (self.celsius * 9/5) + 32
        print("Fahrenheit:", f)

    def to_celsius(self, fahrenheit):
        c = (fahrenheit - 32) * 5/9
        print("Celsius:", c)

t = Temperature(30)

t.to_fahrenheit()
t.to_celsius(86)