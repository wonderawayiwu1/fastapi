import unittest
from calculations import add, subtract, multiply, divide, BankAccount, InsufficientFunds


class TestCalculations(unittest.TestCase):
    def test_add(self):
        for num1, num2, expected in ((3, 2, 5), (7, 1, 8), (12, 4, 16)):
            self.assertEqual(add(num1, num2), expected)

    def test_subtract(self):
        self.assertEqual(subtract(9, 4), 5)

    def test_multiply(self):
        self.assertEqual(multiply(4, 3), 12)

    def test_divide(self):
        self.assertEqual(divide(20, 5), 4)

    def test_bank_set_initial_amount(self):
        self.assertEqual(BankAccount(50).balance, 50)

    def test_bank_default_amount(self):
        self.assertEqual(BankAccount().balance, 0)

    def test_withdraw(self):
        account = BankAccount(50)
        account.withdraw(20)
        self.assertEqual(account.balance, 30)

    def test_deposit(self):
        account = BankAccount(50)
        account.deposit(30)
        self.assertEqual(account.balance, 80)

    def test_collect_interest(self):
        account = BankAccount(50)
        account.collect_interest()
        self.assertEqual(round(account.balance, 6), 55)

    def test_bank_transaction(self):
        for deposited, withdrew, expected in ((200, 100, 100), (50, 10, 40), (1200, 200, 1000)):
            account = BankAccount()
            account.deposit(deposited)
            account.withdraw(withdrew)
            self.assertEqual(account.balance, expected)

    def test_insufficient_funds(self):
        with self.assertRaises(InsufficientFunds):
            BankAccount(50).withdraw(200)
