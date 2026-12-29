#Q13. BankAccount with opening balance.
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def display(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)

b = BankAccount("Rahul", 50000)
b.display()