#Q15. Movie class with three objects.
class Movie:
    def __init__(self, name, language, year):
        self.name = name
        self.language = language
        self.year = year

    def display(self):
        print(self.name, self.language, self.year)

m1 = Movie("3 Idiots", "Hindi", 2009)
m2 = Movie("Pushpa", "Telugu", 2021)
m3 = Movie("KGF", "Kannada", 2018)

m1.display()
m2.display()
m3.display()