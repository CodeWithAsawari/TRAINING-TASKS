#Q21. BankAccount with deposit and withdraw.
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("After Deposit:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("After Withdrawal:", self.balance)
        else:
            print("Insufficient Balance")

b = BankAccount(5000)

b.deposit(2000)
b.withdraw(1000)
b.withdraw(10000)