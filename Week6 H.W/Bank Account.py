class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"New balance: {self.balance} SAR")

    def withdraw(self, amount):
        self.balance -= amount
        print(f"New balance: {self.balance} SAR")

    def show(self):
        print(f"{self.owner} has {self.balance} SAR")


a1 = BankAccount("Sara", 1000)
a1.deposit(500)
a1.withdraw(300)
a1.show()