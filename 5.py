#Q5. Create a Book class and three objects
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print(self.title, self.author, self.price)

b1 = Book("Python", "John", 500)
b2 = Book("Java", "James", 600)
b3 = Book("C Programming", "Dennis", 400)

b1.display()
b2.display()
b3.display()