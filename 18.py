#Q18. Create three Book objects and display details.
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)

b1 = Book("Python", "John", 500)
b2 = Book("Java", "James", 600)
b3 = Book("C++", "Bjarne", 700)

b1.display()
b2.display()
b3.display()