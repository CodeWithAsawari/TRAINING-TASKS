#Q25. LibraryBook issue and return book.
class LibraryBook:
    def __init__(self, title):
        self.title = title
        self.available = True

    def issue(self):
        if self.available:
            self.available = False
            print("Book Issued")
        else:
            print("Book Not Available")

    def return_book(self):
        self.available = True
        print("Book Returned")

    def display(self):
        print("Book:", self.title)
        print("Available:", self.available)

b = LibraryBook("Python Programming")

b.display()
b.issue()
b.display()
b.return_book()
b.display()