#Q29. ATM PIN verification and balance.
class ATM:
    def __init__(self, pin, balance):
        self.pin = pin
        self.balance = balance

    def verify_pin(self, entered_pin):
        if entered_pin == self.pin:
            print("PIN Correct")
            print("Balance:", self.balance)
        else:
            print("Incorrect PIN")

a = ATM(1234, 50000)

a.verify_pin(1234)
a.verify_pin(1111)