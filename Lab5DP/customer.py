from abc import ABC, abstractmethod
from typing import final

from i_observer import IObserver


class Customer(IObserver, ABC):

    def __init__(self, name, account, atm):
        self.name = name
        self.account = account
        self.atm = atm
        self.is_authorized = False

    def login(self):
        if not self.is_authorized:
            self.account.attach(self)
            self.is_authorized = True

    def logout(self):
        self.account.detach(self)
        self.is_authorized = False

    @final
    def update(self, account, amount):
        if not self.is_authorized:
            return

        if account is not self.account:
            return

        if not self._should_withdraw(amount):
            return

        balance = account.getBalance()

        withdraw_amount = self._calc_withdraw_amount(balance)

        if withdraw_amount <= 0:
            return

        withdrawn = self.withdraw(withdraw_amount)

        self._after_withdraw(withdrawn)

    def _should_withdraw(self, amount):
        return True

    @abstractmethod
    def _calc_withdraw_amount(self, balance):
        pass

    def withdraw(self, amount):
        return self.atm.handleWithdrawal(amount)

    def _after_withdraw(self, withdrawn):
        pass