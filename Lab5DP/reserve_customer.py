from customer import Customer


class ReserveCustomer(Customer):

    def __init__(self, name, account, atm, reserve):
        super().__init__(name, account, atm)

        if reserve < 0:
            raise ValueError("Reserve cannot be negative")

        self.reserve = reserve

    def _calc_withdraw_amount(self, balance):
        return max(0, balance - self.reserve)

    def _after_withdraw(self, withdrawn):
        if withdrawn:
            print(f"{self.name}: withdrawal successful")
        else:
            print(f"{self.name}: withdrawal failed")