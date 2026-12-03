import json
import unittest
from pathlib import Path

from account import Account
from atm_controller import ATMController
from i_observer import IObserver
from full_withdrawal_customer import FullWithdrawalCustomer
from reserve_customer import ReserveCustomer


class TestBank(unittest.TestCase):

    def test_json_cases(self):
        path = Path(__file__).with_name("test_data.json")

        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        for case in data["test_cases"]:
            with self.subTest(name=case["name"]):

                account = Account(case["initial_balance"])
                atm = ATMController(account)

                if case["customer_type"] == "full":
                    customer = FullWithdrawalCustomer(
                        "Test Customer", account, atm
                    )

                elif case["customer_type"] == "reserve":
                    customer = ReserveCustomer(
                        "Test Customer",
                        account,
                        atm,
                        case["reserve"]
                    )

                else:
                    self.fail("Unknown customer type")

                customer.login()
                account.deposit(case["deposit"])

                self.assertEqual(
                    account.getBalance(),
                    case["expected_balance"]
                )

                customer.logout()

    def test_duplicate_attach(self):
        account = Account(0)

        class CounterObserver(IObserver):
            def __init__(self):
                self.calls = 0

            def update(self, account, amount):
                self.calls += 1

        observer = CounterObserver()

        account.attach(observer)
        account.attach(observer)

        account.deposit(100)

        self.assertEqual(observer.calls, 1)

    def test_detach(self):
        account = Account(0)

        class CounterObserver(IObserver):
            def __init__(self):
                self.calls = 0

            def update(self, account, amount):
                self.calls += 1

        observer = CounterObserver()

        account.attach(observer)
        account.detach(observer)

        account.deposit(100)

        self.assertEqual(observer.calls, 0)

    def test_detach_unknown_observer(self):
        account = Account(0)

        class EmptyObserver(IObserver):
            def update(self, account, amount):
                pass

        observer = EmptyObserver()

        account.detach(observer)

        self.assertEqual(account.getBalance(), 0)

    def test_detach_during_notification(self):
        account = Account(0)
        calls = []

        class SelfRemovingObserver(IObserver):
            def update(self, account, amount):
                calls.append("first")
                account.detach(self)

        class OtherObserver(IObserver):
            def update(self, account, amount):
                calls.append("second")

        first = SelfRemovingObserver()
        second = OtherObserver()

        account.attach(first)
        account.attach(second)

        account.deposit(100)

        self.assertEqual(calls, ["first", "second"])

    def test_logout_stops_notifications(self):
        account = Account(100)
        atm = ATMController(account)

        customer = FullWithdrawalCustomer(
            "Test Customer", account, atm
        )

        customer.login()
        customer.logout()

        account.deposit(50)

        self.assertEqual(account.getBalance(), 150)

    def test_withdraw_does_not_notify(self):
        account = Account(200)

        class CounterObserver(IObserver):
            def __init__(self):
                self.calls = 0

            def update(self, account, amount):
                self.calls += 1

        observer = CounterObserver()
        account.attach(observer)

        account.withdraw(50)

        self.assertEqual(observer.calls, 0)
        self.assertEqual(account.getBalance(), 150)

    def test_insufficient_funds(self):
        account = Account(100)

        result = account.withdraw(200)

        self.assertFalse(result)
        self.assertEqual(account.getBalance(), 100)

    def test_invalid_deposit(self):
        account = Account(100)

        with self.assertRaises(ValueError):
            account.deposit(-50)

        self.assertEqual(account.getBalance(), 100)


if __name__ == "__main__":
    unittest.main()