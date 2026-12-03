from customer import Customer


class FullWithdrawalCustomer(Customer):

    def _calc_withdraw_amount(self, balance):
        return balance

    def _after_withdraw(self, withdrawn):
        if withdrawn:
            print(f"{self.name}: withdrawal successful")
        else:
            print(f"{self.name}: withdrawal failed")