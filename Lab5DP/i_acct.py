from abc import ABC, abstractmethod


class IAcct(ABC):

    @abstractmethod
    def getBalance(self):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass