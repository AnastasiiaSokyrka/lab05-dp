from i_acct import IAcct
from i_subject import ISubject


class Account(IAcct, ISubject):

    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")

        self.balance = balance
        self.observers = []

    def getBalance(self):
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            return False

        self.balance -= amount
        return True

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.balance += amount
        self.notify(amount)

    def attach(self, observer):
        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self, amount):
        for observer in self.observers.copy():
            observer.update(self, amount)