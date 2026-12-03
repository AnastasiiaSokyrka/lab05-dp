from i_acct import IAcct


class ATMController:

    def __init__(self, account: IAcct):
        self.account = account

    def handleWithdrawal(self, amount):
        if amount <= 0:
            return False

        return self.account.withdraw(amount)