
from account import Account
from atm_controller import ATMController
from full_withdrawal_customer import FullWithdrawalCustomer
from reserve_customer import ReserveCustomer


def main():
    print("BANK SYSTEM")

    account1 = Account(500)
    atm1 = ATMController(account1)

    customer1 = FullWithdrawalCustomer(
        "Ahnesa", account1, atm1
    )

    customer1.login()

    print("\nCustomer 1")
    print("Initial balance:", account1.getBalance())

    account1.deposit(1000)

    print("Final balance:", account1.getBalance())

    customer1.logout()

    account2 = Account(500)
    atm2 = ATMController(account2)

    customer2 = ReserveCustomer(
        "Anastasiia", account2, atm2, reserve=300
    )

    customer2.login()

    print("\nCustomer 2")
    print("Initial balance:", account2.getBalance())

    account2.deposit(1000)

    print("Final balance:", account2.getBalance())

    customer2.logout()


if __name__ == "__main__":
    main()